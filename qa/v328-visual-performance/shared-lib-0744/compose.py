"""Combine two verified local effect ownership changes without replacing the shared dispatcher twice."""
import sys,hashlib
from pathlib import Path
p,o=map(Path,sys.argv[1:]);raw=p.read_bytes()
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(raw)=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
def apply(x,changes):
 for a,b in changes:
  assert x.count(a)==1, (a,x.count(a))
  x=x.replace(a,b,1)
 return x
pos=b'  const pos=ayazBreak?(ayaz?.last||c):flaskImpact?(followFlask?af285Pos(victim):c):ground?c:(t?af285Pos(t):c);'
sh0=b"""  const shadowOwner=f.card==='af37_golge_buyucusu'&&name==='fx_shadow_strike'&&from===9&&to===11?afM42ContactOwner.get(f):null;
  const followShadow=shadowOwner&&shadowOwner.team!==f.team&&shadowOwner.lane===f.lane&&af285Hittable(shadowOwner)&&Math.abs(shadowOwner.x-f.x0)<.012&&units.includes(shadowOwner);
"""
h0=b"""  const healImpact=f.card==='afn_kar_fenercisi'&&name==='fx_frost_heal'&&from===5&&to===15;
  const healOwner=healImpact?afM51HealFxOwner.get(f):null;
  if(healOwner&&(!units.includes(healOwner)||healOwner.hp<=0||healOwner.lane!==f.lane||healOwner.team!==f.team||healOwner._afp177CaptiveBy||afp179IsBuried(healOwner)))return;
"""
sh1=pos.replace(b':ground?c',b':shadowOwner?(followShadow?af285Pos(shadowOwner):c):ground?c')
h1=pos.replace(b'const pos=',b'const pos=healImpact?(healOwner?af285Pos(healOwner):c):')
m42=[
(b'AF285_DEFS.af37_golge_buyucusu={',b'const afM42ContactOwner=new WeakMap();\nAF285_DEFS.af37_golge_buyucusu={'),
(b"    af285LibEmit(u,'fx_shadow_strike',t.x,t.lane,.5,9,11,1.3);",b"    const contact=af285LibEmit(u,'fx_shadow_strike',t.x,t.lane,.5,9,11,1.3);\n    if(contact)afM42ContactOwner.set(contact,t);")]
m51=[
(b'const afM51Queue=new WeakMap();',b'const afM51Queue=new WeakMap(),afM51HealFxOwner=new WeakMap();'),
(b"""      if(afM51Heal(v,v.maxHp*(v===t?.14:.07),u,v===t)>0)
        af285LibEmit(u,'fx_frost_heal',v.x,v.lane,.66,5,15,1.45);""",
 b"""      if(afM51Heal(v,v.maxHp*(v===t?.14:.07),u,v===t)>0){
        const f=af285LibEmit(u,'fx_frost_heal',v.x,v.lane,.66,5,15,1.45);
        if(f)afM51HealFxOwner.set(f,v);
      }""")]
assert sha(apply(raw,m42+[(pos,sh0+sh1)]))=='7d053551acdc92670ea07757830e10bd89686409f5028aa19fad7add1122aac6'
assert sha(apply(raw,m51+[(pos,h0+h1)]))=='e24a4dd4eeea7b598bcb9fd078c5df6336461abbd8acd688ec74c4557022740c'
combined=sh1.replace(b'const pos=',b'const pos=healImpact?(healOwner?af285Pos(healOwner):c):')
edits=m42+m51+[(pos,h0+sh0+combined)]
x=apply(raw,edits)
assert apply(x,[(b,a) for a,b in reversed(edits)])==raw
with o.open('xb') as f:f.write(x)
print(sha(x),len(x))
