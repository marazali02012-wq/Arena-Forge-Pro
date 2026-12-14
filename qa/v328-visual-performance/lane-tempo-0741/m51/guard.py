from pathlib import Path
import sys,hashlib,json
b=Path(sys.argv[1]).read_bytes();sha=lambda x:hashlib.sha256(x).hexdigest()
assert sha(b)=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
parts=[
(b'const afM51Queue=new WeakMap();',b'const afM51Queue=new WeakMap(),afM51HealFxOwner=new WeakMap();'),
(b"""      if(afM51Heal(v,v.maxHp*(v===t?.14:.07),u,v===t)>0)
        af285LibEmit(u,'fx_frost_heal',v.x,v.lane,.66,5,15,1.45);""",
 b"""      if(afM51Heal(v,v.maxHp*(v===t?.14:.07),u,v===t)>0){
        const f=af285LibEmit(u,'fx_frost_heal',v.x,v.lane,.66,5,15,1.45);
        if(f)afM51HealFxOwner.set(f,v);
      }"""),
(b"""  const pos=ayazBreak?(ayaz?.last||c):flaskImpact?(followFlask?af285Pos(victim):c):ground?c:(t?af285Pos(t):c);""",
 b"""  const healImpact=f.card==='afn_kar_fenercisi'&&name==='fx_frost_heal'&&from===5&&to===15;
  const healOwner=healImpact?afM51HealFxOwner.get(f):null;
  if(healOwner&&(!units.includes(healOwner)||healOwner.hp<=0||healOwner.lane!==f.lane||healOwner.team!==f.team||healOwner._afp177CaptiveBy||afp179IsBuried(healOwner)))return;
  const pos=healImpact?(healOwner?af285Pos(healOwner):c):ayazBreak?(ayaz?.last||c):flaskImpact?(followFlask?af285Pos(victim):c):ground?c:(t?af285Pos(t):c);""")]
def apply(v,ps):
 for a,z in ps:
  assert v.count(a)==1
  v=v.replace(a,z,1)
 return v
q=apply(b,parts);assert apply(q,[(z,a) for a,z in reversed(parts)])==b
if len(sys.argv)==3:sys.stdout.buffer.write(apply(Path(sys.argv[2]).read_bytes(),parts))
else:print(json.dumps({'baseline':sha(b),'candidate':sha(q),'delta':len(q)-len(b),'exact_reverse':True}))
