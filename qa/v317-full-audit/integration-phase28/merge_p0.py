#!/usr/bin/env python3
"""Exact composition of b401669 and e815784, private test candidate only."""
import hashlib, json, re, subprocess, tempfile
from pathlib import Path
BASE='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
ART='2c5a58652b047026c5d9843ee1088bf6fe448fd6cf80b58b5aee233fcd79705a'
COMBAT='1f268288d76f7c73805b18806451941bdccc2b1b4d60d9ae9aafe55fd6407d98'
HURT=((b"const extendedHurt = type==='afn_gece_yirticisi'||type==='afn_toprak_yarici';",b"const extendedHurt = type==='afn_gece_yirticisi'||type==='afn_toprak_yarici'||type==='afn_donuk_mizrakci';"),)
SLOT=tuple((a.encode(),b.encode()) for a,b in [
 ('    if(meleeSlotWanted){\n      const sameSideBlocker=', '    if(meleeSlotWanted){\n      // Slot choices affect collision/attack access; never use cosmetic phase here.\n      const middleFrontSide=u.lane===1&&friendlyBlocker?._afMeleeSlotActive===1?friendlyBlocker._afMeleeFlankSide:null;\n      const sameSideBlocker='),
 ('if(!currentValid||(crowdPassReady&&sameSideBlocker)){','if(!currentValid||(crowdPassReady&&(sameSideBlocker||(middleFrontSide!==null&&middleFrontSide===u._afMeleeFlankSide)))){'),
 ("const preferred=u.lane===0?1:(u.lane===2?-1:(((Math.floor(Math.abs(u.phase||0)*10)%2)===0)?-1:1));","const preferred=u.lane===2?-1:1;\n        const guarded=u.lane===1&&friendlyBlocker?new Set(units.filter(v=>v!==u&&v!==target&&v.hp>0&&v.team===u.team&&v.lane===u.lane&&!v.isBarrier&&v._afMeleeSlotActive===1&&(u.team==='ally'?(v.x>u.x&&v.x<target.x):(v.x<u.x&&v.x>target.x))).map(v=>v._afMeleeFlankSide)):null;"),
 ('if(!flankers.length)chosen=0;', 'if(!flankers.length&&!guarded?.has(0))chosen=0;'),
 ('chosen=priority.find(side=>!occupied.has(side));','chosen=priority.find(side=>!occupied.has(side)&&!guarded?.has(side))??priority.find(side=>!occupied.has(side)&&side!==middleFrontSide)??priority.find(side=>!occupied.has(side));'),
 ('chosen===friendlyBlocker._afMeleeFlankSide','chosen===friendlyBlocker?._afMeleeFlankSide'),
 ('const alternative=priority.find(side=>side!==u._afMeleeFlankSide&&!occupied.has(side));','const alternative=priority.find(side=>side!==u._afMeleeFlankSide&&!occupied.has(side)&&!guarded?.has(side))??priority.find(side=>side!==u._afMeleeFlankSide&&!occupied.has(side));'),
])
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok,msg):
    if not ok:raise ValueError(msg)
def swap(b,edits):
    for a,z in edits:
        need(b.count(a)==1 and z not in b,'anchor mismatch: '+a[:70].decode());b=b.replace(a,z,1)
    return b
def reverse(edits):return tuple((b,a) for a,b in reversed(edits))
def build(base):
    need(sha(base)==BASE,'wrong input')
    a=swap(base,HURT); c=swap(base,SLOT)
    need(sha(a)==ART and sha(c)==COMBAT,'agent output mismatch')
    out=swap(a,SLOT);need(swap(c,HURT)==out,'order mismatch')
    need(swap(out,reverse(SLOT))==a and swap(out,reverse(HURT))==c and swap(out,reverse(HURT+SLOT))==base,'rollback mismatch')
    pat=rb'<script\b([^>]*)>(.*?)</script\s*>';x,y=re.findall(pat,base,re.S|re.I),re.findall(pat,out,re.S|re.I)
    need(len(x)==len(y)==116,'script count mismatch');delta=[i for i,(u,v) in enumerate(zip(x,y)) if u!=v]
    with tempfile.TemporaryDirectory() as d:
        for i in delta:
            edits=tuple((a,b) for a,b in HURT+SLOT if a in x[i][1]);need(edits and swap(x[i][1],edits)==y[i][1] and x[i][0]==y[i][0],'unexpected script change')
            p=Path(d)/f'{i}.js';p.write_bytes(y[i][1]);subprocess.run(['node','--check',str(p)],check=True,capture_output=True)
    return out,{'base':BASE,'art':ART,'combat':COMBAT,'candidate':sha(out),'bytes':len(out),'scripts':len(x),'changed_scripts':delta,'order_independent':True,'rollback_exact':True,'syntax':'PASS','release_approved':False}
if __name__=='__main__':
    import sys
    z,r=build(Path(sys.argv[1]).read_bytes())
    with Path(sys.argv[2]).open('xb') as f:f.write(z)
    print(json.dumps(r,indent=2))
