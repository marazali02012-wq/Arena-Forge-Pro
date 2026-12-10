#!/usr/bin/env python3
"""Compose the pinned Sky guide presentation patch into the private seven-fix candidate."""
import argparse, hashlib, json, re, subprocess, tempfile
from pathlib import Path
BASE='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
PRIOR='8ff3d4ea273195258c4238b75d9dda661435432ddf3fb1822ae4605611aaed3e'
SKY='4e8cafa816ce7e49b669c9ebf019a65e85eb73ecfa8e1adee29e581ad2c6d5e7'
MARKS=(
 ("""if(id==='sky'){const k=s36.sky||{};const lv=Math.max(1,+k.level||1);o.rewards='Zaferde +'+fmt(60+lv*5)+' kredi (60 + ada×5); muhafız adalarında +6 yadigâr tozu ve kahraman parçası. Kupa değişmez.';o.startLabel='ADA '+fmt(lv)+' — DEVAM ET';}""",
  """if(id==='sky'){const k=s36.sky||{};const lv=Math.max(1,+k.level||1),bonus=fmt(60+lv*5);o.rewards='Zaferde +'+bonus+' kredi (60 + ada×5); muhafız adalarında +6 yadigâr tozu ve kahraman parçası. Kupa değişmez.';o.guideRewards=()=>{const r=window.__AFPModeRewardSystemV37858?.defs?.()?.sky;const crystal=r&&r.win>0?' Galibiyette +'+fmt(r.win)+' Gök Kristali'+(r.stageEvery&&r.bonus?' (her '+fmt(r.stageEvery)+'. adada +'+fmt(r.bonus)+' ek)':'')+'.':'';return 'Genel maç ödülüne ek ada bonusu: +'+bonus+' kredi.'+crystal+' Muhafız adalarında +6 yadigâr tozu ve kahraman parçası. Kupa değişmez.';};o.startLabel='ADA '+fmt(lv)+' — DEVAM ET';}"""),
 ("""(o.rewards?'<section><h3>Ödül</h3><p>'+esc(o.rewards)+'</p></section>':'')""",
  """(o.rewards?'<section><h3>Ödül</h3><p>'+esc(typeof o.guideRewards==='function'?o.guideRewards():o.rewards)+'</p></section>':'')"""),
)
EDITS=tuple((a.encode(),b.encode()) for a,b in MARKS)
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok,msg):
    if not ok:raise ValueError(msg)
def swap(b,edits):
    for a,z in edits:
        need(b.count(a)==1 and z not in b,'anchor mismatch');b=b.replace(a,z,1)
    return b
TEST=r'''const A=require('node:assert/strict');const [old,fix,oldHtml,newHtml]=JSON.parse(process.argv[1]);
function view(code,html,lv,id='sky',defs=true){const s36={sky:{level:lv}},o={rewards:'Other reward',startLabel:'Other'},fmt=String,esc=String,window=defs?{__AFPModeRewardSystemV37858:{defs:()=>({sky:{win:2,stageEvery:5,bonus:3}})}}:{};eval(code);return {card:o.rewards,start:o.startLabel,guide:eval(html)};}
for(const lv of [1,2,5,10,9999]){const a=view(old,oldHtml,lv),b=view(fix,newHtml,lv);A.equal(a.card,b.card);A.equal(a.start,b.start);A.match(b.guide,new RegExp('ek ada bonusu: \\+'+(60+lv*5)+' kredi'));A.match(b.guide,/\+2 Gök Kristali/);A.match(b.guide,/her 5\. adada \+3 ek/);A.doesNotMatch(a.guide,/ek ada bonusu/);}
A.deepEqual(view(old,oldHtml,1,'tower'),view(fix,newHtml,1,'tower'));
A.doesNotMatch(view(fix,newHtml,1,'sky',false).guide,/Gök Kristali/);
console.log(JSON.stringify({levels:5,otherMode:1,missingRewardDefinitions:1,passed:7,scope:'extracted presentation code, simulated reward definitions'}));'''
def build(base,prior):
    need(sha(base)==BASE and sha(prior)==PRIOR,'wrong source')
    standalone=swap(base,EDITS);need(sha(standalone)==SKY,'agent hash mismatch')
    out=swap(prior,EDITS)
    need(swap(out,[(b,a) for a,b in reversed(EDITS)])==prior,'rollback mismatch')
    pat=rb'<script\b([^>]*)>(.*?)</script\s*>';a,b=re.findall(pat,prior,re.I|re.S),re.findall(pat,out,re.I|re.S)
    need(len(a)==len(b),'script count mismatch')
    delta=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y]
    with tempfile.TemporaryDirectory() as t:
        for i in delta:
            applicable=[(x,y) for x,y in EDITS if x in a[i][1]]
            need(applicable and a[i][0]==b[i][0] and swap(a[i][1],applicable)==b[i][1],'unexpected script change')
            p=Path(t)/f'{i}.js';p.write_bytes(b[i][1]);subprocess.run(['node','--check',str(p)],check=True,capture_output=True)
    q=subprocess.run(['node','-e',TEST,json.dumps([*MARKS[0],*MARKS[1]])],check=True,capture_output=True,text=True)
    return out,{'base':BASE,'prior':PRIOR,'standalone':SKY,'candidate':sha(out),'bytes':len(out),'script_count':len(a),'changed_scripts':delta,'syntax':'PASS','rollback':'BYTE_IDENTICAL','guide_tests':json.loads(q.stdout),'release_approved':False}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('base','prior','output'):p.add_argument(n,type=Path)
    a=p.parse_args();out,result=build(a.base.read_bytes(),a.prior.read_bytes())
    with a.output.open('xb') as f:f.write(out)
    print(json.dumps(result,indent=2))
