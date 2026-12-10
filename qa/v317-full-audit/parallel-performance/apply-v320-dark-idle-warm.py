#!/usr/bin/env python3
"""Optional exact QA candidate. Never overwrites an input or patches another build.
Usage: apply-v320-dark-idle-warm.py source.html candidate.html
       apply-v320-dark-idle-warm.py candidate.html reverted.html --revert
"""
from pathlib import Path
from hashlib import sha256
from sys import argv
BASE='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
CANDIDATE='73a997fb1a114324790cf45c6dbc6a55eb4bb1772a602bd4683f81e679abd07b'
old=b"const af36BaseTick=tick;\ntick=function(ts){const r=af36BaseTick.apply(this,arguments);af36BossSpecialAttackTick();"
new=b"""const af36BaseTick=tick;
let afp263DarkAtlasForMatch=null;
tick=function(ts){const r=af36BaseTick.apply(this,arguments);af36BossSpecialAttackTick();
 if(playing&&gameMode==='duel'&&af35MatchKind==='dark'&&afp263DarkAtlasForMatch!==matchStats){
  try{
   const next=af263DuelBossDef();
   if(next){afp263DarkAtlasForMatch=matchStats;af263BossImg(next.key.slice(7),'idle');}
  }catch(_){}
 }"""
if len(argv) not in (3,4) or (len(argv)==4 and argv[3]!='--revert'):
    raise SystemExit(__doc__)
src,dst=map(Path,argv[1:3])
rev=len(argv)==4
data=src.read_bytes()
assert sha256(data).hexdigest()==(CANDIDATE if rev else BASE),'unexpected source hash'
a,b=(new,old) if rev else (old,new)
assert data.count(a)==1,'unexpected patch anchor'
out=data.replace(a,b,1)
assert sha256(out).hexdigest()==(BASE if rev else CANDIDATE),'unexpected result hash'
with dst.open('xb') as f:f.write(out)
print(sha256(out).hexdigest())
