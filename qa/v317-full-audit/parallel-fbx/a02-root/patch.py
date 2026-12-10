"""Scoped A02-only existing vines renderer fix. Input exact dev c5c6bc98, dry output."""
import sys
from pathlib import Path
from hashlib import sha256
src,out=map(Path,sys.argv[1:]); base=doc=src.read_bytes()
h=lambda b:sha256(b).hexdigest()
assert h(doc)=='c5c6bc98499926379536bb054fef7d755637fdf150f8ad5eae96e6d9accafd49'
a=b"""  const t=units.find(v=>v&&v.lane===f.lane&&Math.abs(v.x-f.x0)<.012&&v.hp>0);
  const pos=f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'?c:(t?af285Pos(t):c);
  af285FxFrame(name,frame,pos.x,pos.y+2,(pos.px||c.px)*sc,1,f.team==='enemy');"""
b=b"""  const rootVines=f.card==='afn_kok_titani'&&name==='fx_vines12';
  const bound=rootVines&&from===4?afA02VineVictims.get(f):null;
  if(bound&&(!units.includes(bound)||bound.hp<=0||bound.lane!==f.lane||!(bound._af264RootUntil>elapsed)))return;
  const t=rootVines?(bound||null):units.find(v=>v&&v.lane===f.lane&&Math.abs(v.x-f.x0)<.012&&v.hp>0);
  const pos=f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'?c:(t?af285Pos(t):c);
  af285FxFrame(name,frame,pos.x,pos.y+2,(pos.px||c.px)*sc,1,f.team==='enemy');"""
c=b"""AF285_DEFS.afn_kok_titani={
"""
d=b"""const afA02VineVictims=new WeakMap();
AF285_DEFS.afn_kok_titani={
"""
e=b"""      if(af264Root(t,1.2))af285LibEmit(u,'fx_vines12',t.x,u.lane,.60,4,11,1.42);"""
f=b"""      if(af264Root(t,1.2)){
        const effect=af285LibEmit(u,'fx_vines12',t.x,u.lane,.60,4,11,1.42);
        if(effect)afA02VineVictims.set(effect,t);
      }"""
pairs=((a,b),(c,d),(e,f))
for old,new in pairs:
    assert doc.count(old)==1
    doc=doc.replace(old,new,1)
original=doc
for old,new in reversed(pairs):
    assert doc.count(new)==1
    doc=doc.replace(new,old,1)
assert base==doc
with out.open('xb') as fh:fh.write(original)
print(h(original))
