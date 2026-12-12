#!/usr/bin/env python3
"""Integrate exact trophy receipt candidate into the private six-fix source."""
import argparse, hashlib, json, re, subprocess, tempfile
from pathlib import Path
BASE='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
PRIOR='89507989b769c4db99bd11be206c0c9abda8280c741b7b50319f7fe1d7c8fa96'
TROPHY='e36719358c941e88cff81fcc935f99c752b7fad71a3edf01f7f99858ea2edf90'
START="""  const p=P(),cr0=Math.max(0,+p.credits||0),before=new Set(d.nodes.filter(x=>x.st==='claimed').map(x=>x.key));"""
RECEIPT="""   rdFillInfo(key,'✓ '+n.title+' alındı'+(dcr>0?' · +'+fmt(dcr)+' kredi hesaba eklendi':'')+(n.char?' · koleksiyona eklendi':'')+extra+(saved?' · kaydedildi':' · UYARI: kayıt doğrulanamadı'));"""
NEW="""   const parts=[];
   if(saved){
    const ids=new Set(fresh.flatMap(x=>[x.parts,x.hero]).filter(Boolean));
    const bridge=window.__AFP171Bridge;
    for(const id of ids){
     const added=(+p2.shards?.[id]||0)-(+shardsBefore[id]||0);
     if(added>0)parts.push((bridge?.getTrophyHeroInfo?.(id)?.name||'Minyon')+' +'+fmt(added)+' geliştirme parçası');
    }
   }
   const award=n.parts?'Kupa Yolu ödülü':n.title;
   rdFillInfo(key,'✓ '+award+' alındı'+(dcr>0?' · +'+fmt(dcr)+' kredi hesaba eklendi':'')+(parts.length?' · '+parts.join(' · '):'')+(n.char?' · koleksiyona eklendi':'')+extra+(saved?' · kaydedildi':' · UYARI: kayıt doğrulanamadı'));"""
EDITS=tuple((a.encode(),b.encode()) for a,b in ((START,START+'\n  const shardsBefore={...(p.shards||{})};'),(RECEIPT,NEW)))
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok,msg):
    if not ok:raise ValueError(msg)
def swap(b,edits):
    for a,z in edits:
        need(b.count(a)==1 and (z in a or z not in b),'anchor mismatch');b=b.replace(a,z,1)
    return b
def cut(b,a,z,last=False):
    i=b.rindex(a) if last else b.index(a);return b[i:b.index(z,i)]
def build(base,prior):
    need(sha(base)==BASE and sha(prior)==PRIOR,'wrong source')
    single=swap(base,EDITS);need(sha(single)==TROPHY,'agent hash mismatch')
    out=swap(prior,EDITS)
    need(swap(out,[(b,a) for a,b in reversed(EDITS)])==prior,'rollback mismatch')
    for a,z,last in [(b'const TROPHY_RANKS=[',b'// Migrate older profiles:',True),(b'function rdOwned(){',b' let rdReadyMemo=',False)]:
        need(cut(base,a,z,last)==cut(prior,a,z,last)==cut(out,a,z,last),'settlement/data changed')
    a,z=b'function rdClaim(key){',b'\n function rdRules(){'
    need(cut(base,a,z)==cut(prior,a,z) and cut(single,a,z)==cut(out,a,z),'receipt differs from tested agent')
    p=rb'<script\b([^>]*)>(.*?)</script\s*>';x,y=re.findall(p,prior,re.I|re.S),re.findall(p,out,re.I|re.S)
    need(len(x)==len(y),'script count mismatch');delta=[i for i,(a,b) in enumerate(zip(x,y)) if a!=b];need(len(delta)==1,'script delta mismatch');i=delta[0]
    need(x[i][0]==y[i][0] and swap(x[i][1],EDITS)==y[i][1],'unexpected change')
    with tempfile.TemporaryDirectory() as d:
        f=Path(d)/'changed.js';f.write_bytes(y[i][1]);subprocess.run(['node','--check',str(f)],check=True,capture_output=True)
    return out,{'base':BASE,'prior':PRIOR,'standalone':TROPHY,'candidate':sha(out),'bytes':len(out),'script_count':len(x),'changed_script':i,'syntax':'PASS','rollback':'BYTE_IDENTICAL','settlement':'BYTE_IDENTICAL','release_approved':False}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('base','prior','output'):p.add_argument(n,type=Path)
    a=p.parse_args();out,result=build(a.base.read_bytes(),a.prior.read_bytes())
    with a.output.open('xb') as f:f.write(out)
    print(json.dumps(result,indent=2))
