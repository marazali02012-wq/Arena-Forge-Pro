"""Exact V320 QA only: avoid both ordinary M01 poses overcommitting together."""
from hashlib import sha256
from pathlib import Path
import sys
base,out=map(Path,sys.argv[1:])
stock=base.read_bytes()
assert sha256(stock).hexdigest()=="585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777"
old=b"    const cap=af310MeleeClearance(u,liveTgt)>.054?px*.22:px*.5;\n    lunge=Math.max"
new=b"""    const cap=af310MeleeClearance(u,liveTgt)>.054?px*.22:px*.5;
    // G01: limit only the rendered forward step of an ordinary same-lane M01 duel.
    // Unit coordinates, attack/target rules and all special travel remain untouched.
    const swordPair=u.heroType==='af37_kilicli_asker'&&liveTgt.heroType===u.heroType&&
      u.team!==liveTgt.team&&u.lane===liveTgt.lane&&!u._afBattleGhost&&!liveTgt._afBattleGhost&&
      !(u._af285S>0)&&!(liveTgt._af285S>0);
    const visibleCap=swordPair?Math.min(cap,px*.12):cap;
    lunge=Math.max"""
a=old+b"(0,Math.min(cap,Math.abs(laneX(liveTgt.x)-x)-half-reach));}"
z=new+b"(0,Math.min(visibleCap,Math.abs(laneX(liveTgt.x)-x)-half-reach));}"
assert stock.count(a)==1
patched=stock.replace(a,z,1)
assert patched.replace(z,a,1)==stock
with out.open("xb") as f:f.write(patched)
print(sha256(patched).hexdigest())
