#!/usr/bin/env python3
"""Apply verified season display fix to the private five-patch candidate."""
from pathlib import Path
from hashlib import sha256
import argparse, re, subprocess, tempfile, json
BASE='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
PRIOR='625f535337d0f1d8333c67cf84d10f56255aa2759da3d28ae516462bbaf355ef'
SEASON='2fe02908b84519709802d3782190ad81e70a32eb8eda096022f1a9ff448a6da2'
EDITS=tuple((a.encode(),b.encode()) for a,b in (
("const locked=W.status==='locked',opens=(W.w-1)*7+1-st.day;",'''const locked=W.status==='locked',past=W.status==='past',opens=(W.w-1)*7+1-st.day;
    const ended=text=>'<span class="af4-btn af4-btnDim af4-sm afp-se-dis">'+text+'</span>';
    const weekBtn=(g,hint)=>past&&!g.ready&&!g.claimed?ended(hint):btn(g.id,g.ready,g.claimed,locked,'goal');'''),
("W.status==='past'?'<span class=\"afp-se-badge\">GEÇEN HAFTA</span>'","past?'<span class=\"afp-se-badge\">GEÇMİŞ HAFTA</span>'"),
("btn(g.id,g.ready,g.claimed,locked,'goal')+'</li>').join('');","weekBtn(g,'SÜRESİ DOLDU')+'</li>').join('');"),
("btn(b.id,b.ready,b.claimed,locked,'goal')+'</li>';","weekBtn(b,W.goals.every(g=>g.claimed||g.ready)?'HEDEF ÖDÜLLERİNİ AL':'SÜRESİ DOLDU')+'</li>';")))
def digest(b):return sha256(b).hexdigest()
def need(ok,msg):
    if not ok:raise ValueError(msg)
def swap(data,edits):
    for a,b in edits:
        need(data.count(a)==1 and b not in data,'nonunique or already applied anchor')
        data=data.replace(a,b,1)
    return data
def cut(s,start,end):
    a=s.index(start);return s[a:s.index(end,a)]
def renderer(s):return cut(s,b'function seasonEvHtml(){',b'\n function scrEvent(){').decode()
def systems(s):return cut(s,b'function afpSeTimeline(now=Date.now()){',b'function afpSeasonPassClaim(track,level){')
def build(base,prior):
    need(digest(base)==BASE and digest(prior)==PRIOR,'wrong input SHA')
    stock=swap(base,EDITS);need(digest(stock)==SEASON,'agent output mismatch')
    out=swap(prior,EDITS);reverse=[(b,a) for a,b in reversed(EDITS)]
    need(swap(out,reverse)==prior,'rollback mismatch')
    need(renderer(base)==renderer(prior),'prior renderer differs')
    need(renderer(stock)==renderer(out),'merged renderer differs')
    need(systems(prior)==systems(out),'season timeline/claims changed')
    pat=rb'<script\b([^>]*)>(.*?)</script\s*>'
    a,b=re.findall(pat,prior,re.I|re.S),re.findall(pat,out,re.I|re.S)
    need(len(a)==len(b),'script count mismatch');delta=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y]
    need(len(delta)==1,'unexpected script delta');i=delta[0]
    need(a[i][0]==b[i][0] and swap(a[i][1],EDITS)==b[i][1],'script boundary changed')
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)/'changed.js';p.write_bytes(b[i][1]);subprocess.run(['node','--check',str(p)],check=True,capture_output=True)
    return out,{'base':BASE,'prior':PRIOR,'season_standalone':SEASON,'candidate':digest(out),'bytes':len(out),'script_count':len(a),'changed_script':i,'syntax':'PASS','rollback':'BYTE_IDENTICAL','season_claim_logic':'BYTE_IDENTICAL','release_approved':False}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('base','prior','output'):p.add_argument(n,type=Path)
    a=p.parse_args();out,result=build(a.base.read_bytes(),a.prior.read_bytes())
    with a.output.open('xb') as f:f.write(out)
    print(json.dumps(result,indent=2))
