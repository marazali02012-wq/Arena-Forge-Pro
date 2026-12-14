from pathlib import Path
import sys,hashlib,json
b=Path(sys.argv[1]).read_bytes();h=lambda x:hashlib.sha256(x).hexdigest()
assert h(b)=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
parts=[
(b'const AFP298_BODYFX = new WeakMap();',b'const AFP298_BODYFX = new WeakMap(), afM57SheetOwner = new WeakMap();'),
(b"    if(e.at==='body')AFP298_BODYFX.set(u,f);",b"    if(e.at==='body'){AFP298_BODYFX.set(u,f);if(u.heroType==='afn_sedef_pervane'&&e.s===31)afM57SheetOwner.set(f,u);}"),
(b'  const im = afp298Img(e.s); if (!im) return;',b"""  if(f.card==='afn_sedef_pervane'&&e.s===31){
    const u=afM57SheetOwner.get(f);
    if(u&&(AFP298_BODYFX.get(u)!==f||!units.includes(u)||u.hp<=0||u._afBattleGhost||u._afp177CaptiveBy||
       afp179IsBuried(u)||af264Buried(u)||af264Hidden(u)||u.lane!==f.lane||u.team!==f.team))return;
  }
  const im = afp298Img(e.s); if (!im) return;""")]
def apply(v,ps):
 for a,z in ps:
  assert v.count(a)==1
  v=v.replace(a,z,1)
 return v
q=apply(b,parts)
assert apply(q,[(z,a) for a,z in reversed(parts)])==b
if len(sys.argv)==3:sys.stdout.buffer.write(apply(Path(sys.argv[2]).read_bytes(),parts))
else:print(json.dumps({'input':h(b),'candidate':h(q),'delta':len(q)-len(b),'restoration':h(b),'parts':3}))
