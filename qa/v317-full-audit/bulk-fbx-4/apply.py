from pathlib import Path
import ast,hashlib,json,sys
A=Path(sys.argv[1]); raw=Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='b5faaf9f094b4bb0be45694809df02f59f2e47e6642cc622bcf4eb93a6daa36a'
s=raw.decode()
effects=[
 ('49','M49_WRISTS','chain.js','afM49RootDraw'),
 ('50','M50_BREATH','song.js','afM50Draw'),
 ('51','M51_LIFT','lantern.js','afM51Draw'),
 ('52','M52_LOCK','repair.js','afM52Draw'),
 ('53','M53_PULL','thread.js','afM53Draw'),
 ('54','M54_TUG','cord.js','afM54Fly'),
 ('55','M55_INTERACT','clock.js','afM55Draw'),
 ('58','M58_HOOK','jaw.js','afM58Draw'),
 ('59','M59_THRUST','chain.js','afM59Draw')]
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:150])
 s=s.replace(a,b,1)
draws=[]; libs=[]
for n,key,file,draw in effects:
 d,=A.glob(f'm{n}-*')
 raw=(d/'keys.json').read_bytes(); keys=json.loads(raw)
 assert isinstance(keys,list) and len(keys)>7
 libs.append(f'// V310 M{n} sample SHA256 {hashlib.sha256(raw).hexdigest()}\nconst {key}='+json.dumps(keys,separators=(',',':'))+';\n'+(d/file).read_text())
 for st in ast.parse((d/'patch.py').read_text()).body:
  z=st.value if isinstance(st,ast.Expr) else None
  if not isinstance(z,ast.Call) or not isinstance(z.func,ast.Name) or z.func.id!='e':continue
  a,b=(ast.literal_eval(x) for x in z.args)
  if a.startswith('const labelX=') or a=='afM48Commit(q,h);' or a.startswith('\n}\n\n/* ---- ortak'):continue
  e(a,b)
 draws.append(draw)
# Use the current heal queue. It drains the same original call once and only exposes the actual return to the renderer.
e('for(const q of af378Heals.splice(0))af327HealUnit(q[0],q[1],q[2],q[3]);',
  'for(const q of af378Heals.splice(0)){const h=af327HealUnit(q[0],q[1],q[2],q[3]);afM51Commit(q,h);}')
mark='function af285Draw(){'
e(mark,'\n'.join(libs)+'\nconst afBulkFx4Draws=['+','.join(draws)+'];\n'+mark)
# In af285Draw after normal per-unit effects, before HUD; no legacy label positions.
mark='\n}\n\n/* ---- ortak çizim parçaları ---- */\nfunction af285Text'
e(mark,'\n  for(const render of afBulkFx4Draws){ctx.save();try{render();}finally{ctx.restore();}}'+mark)
raw=s.encode()
Path(sys.argv[3]).write_bytes(raw)
print(hashlib.sha256(raw).hexdigest())
