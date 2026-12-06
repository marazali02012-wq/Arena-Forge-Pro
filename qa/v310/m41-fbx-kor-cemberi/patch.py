from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='b8360e2c8ada0d9431ea160f0198d04f5bbb7d38d8c081a23cf668dba23e672d'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M41_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_mavi_buyucu')K.restArm","||K.name==='af37_mavi_buyucu'||K.name==='af37_ates_buyucusu')K.restArm")
e('||P.m40Pose)m09Hands(', '||P.m40Pose||P.m41Pose)m09Hands(')
e('||P.m40Pose);','||P.m40Pose||P.m41Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m41=K.name==='af37_ates_buyucusu'&&K.restArm&&!env.dead&&!env.stun&&env.m41&&m01Sample(M41_KEYS[env.m41.k],env.m41.q);
  P.m41Pose=m41&&m41[8]>.001?m41:null;
''')
i('  if(u.heroType===afM40Kind)env.m40=',"  if(u.heroType===afM41Kind)env.m41=afM41Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'kor.js').read_text()+'\n')
i("      if(f.card===afM40Kind&&f.k==='ability_bolt'", "      if(f.card===afM41Kind&&(f.k==='ember_ring'||f.k==='fire_pillar')&&afM41Draw(f,p))continue;\n")
e("||f.card===afM15Kind||f.card===afM17Kind;","||f.card===afM15Kind||f.card===afM17Kind||f.card===afM41Kind;")
e("const labelX=(f.card===afM30Kind", "const labelX=(f.card===afM41Kind||f.card===afM30Kind")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
