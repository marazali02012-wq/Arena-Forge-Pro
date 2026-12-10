#!/usr/bin/env python3
"""Compose remaining 63f44aa crowd-pass fix over exact eleven-patch HTML.
The already deterministic guarded melee slot in e815784 is left untouched.
No live deployment, no full-match or visual acceptance.
"""
from pathlib import Path
import hashlib, re, subprocess, json, sys
BASE='af196cb3808279c67ee2fc7ecacfeb3ed66e47580180dd2af197fa2dcd234832'
NINE='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
AGENT='ba9f4095c57beca223dd006654b6dfac1c5268458d0882411c20575e47ac78f5'
HELPER=b'''function af214M01SlotBit(seed,t,lane,team,x,member){
  const nx=Math.max(0,Math.min(1,team==='enemy'?1-x:x));
  const spawnMs=Math.max(0,Math.min(3600000,Math.round(t*1000)))|0;
  const spawnX=Math.round(nx*100000)|0;
  let h=(seed>>>0)^Math.imul(spawnMs,0x9e3779b1)^Math.imul(spawnX,0x85ebca6b)^Math.imul(((lane|0)&3)+1,0xc2b2ae35)^Math.imul(((member|0)&1)+1,0x27d4eb2d);
  h=Math.imul(h^(h>>>16),0x7feb352d);h=Math.imul(h^(h>>>15),0x846ca68b);return (h^(h>>>16))&1;
}
function af214CrowdSlotBit(u){
  return u._afM01SlotBit===0||u._afM01SlotBit===1?u._afM01SlotBit:Math.floor(Math.abs(u.phase||0)*10)%2;
}
'''
M=b'function af214SpawnSquad(type,team,lane,xs,stats,level){'
BEFORE=b'    units.push(unit);\n    af264Start(unit);\n    if(!enemy){'
AFTER=b"    if(type==='af37_kilicli_asker'&&unit.lane===1)\n      Object.defineProperty(unit,'_afM01SlotBit',{value:af214M01SlotBit(af330Seed,unit.spawnedAt,unit.lane,unit.team,unit.x,i)});\n"+BEFORE
READ=b'Math.floor(Math.abs(u.phase||0)*10)%2'
CROWD=b'const prefer=(u.lane===0?1:(u.lane===2?-1:(('+READ+b')?1:-1)));'
FIX=CROWD.replace(READ,b'af214CrowdSlotBit(u)')
EDITS=((CROWD,FIX),(M,HELPER+M),(BEFORE,AFTER))
def sha(b):return hashlib.sha256(b).hexdigest()
def apply(b,edits):
    for old,new in edits:
        assert b.count(old)==1,(old[:70],b.count(old));b=b.replace(old,new,1)
    return b
if __name__=='__main__':
    nine=Path(sys.argv[1]).read_bytes();base=Path(sys.argv[2]).read_bytes()
    assert sha(nine)==NINE and sha(base)==BASE
    assert nine.count(READ)==2 and base.count(READ)==1
    agent=apply(nine.replace(READ,b'af214CrowdSlotBit(u)'),EDITS[1:]);assert sha(agent)==AGENT
    out=apply(base,EDITS);assert apply(out,tuple((b,a) for a,b in reversed(EDITS)))==base
    assert base.count(b'const preferred=u.lane===2?-1:1;')==out.count(b'const preferred=u.lane===2?-1:1;')==1
    pattern=rb'<script\b([^>]*)>(.*?)</script\s*>'
    x,y=re.findall(pattern,base,re.S|re.I),re.findall(pattern,out,re.S|re.I);assert len(x)==len(y)==116
    changed=[i for i,(a,b) in enumerate(zip(x,y)) if a!=b]
    for i in changed:subprocess.run(['node','--check'],input=y[i][1],check=True,capture_output=True)
    with Path(sys.argv[3]).open('xb') as f:f.write(out)
    print(json.dumps({'base':BASE,'agent':AGENT,'candidate':sha(out),'bytes':len(out),'changed_scripts':changed,'rollback_exact':True,'syntax':'PASS','scope':'remaining crowd-pass only, guarded melee retained'},indent=2))
