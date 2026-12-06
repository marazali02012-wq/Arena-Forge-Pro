from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='b6ded4faa04801079ca1b1b2755bb6cc19e4df444c859ba0a404c9ff9a5e5aef'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M44_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_isik_sifacisi')K.restArm","||K.name==='af37_isik_sifacisi'||K.name==='af37_nekromanci')K.restArm")
e('||P.m43Pose)m09Hands(', '||P.m43Pose||P.m44Pose)m09Hands(')
e('||P.m43Pose);','||P.m43Pose||P.m44Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m44=K.name==='af37_nekromanci'&&K.restArm&&!env.dead&&!env.stun&&env.m44&&m01Sample(M44_KEYS,env.m44.q);
  P.m44Pose=m44&&m44[8]>.001?m44:null;
''')
i('  if(u.heroType===afM43Kind)env.m43=',"  if(u.heroType===afM44Kind)env.m44=afM44Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'soul.js').read_text()+'\n')
i("  afM43Draw();","  afM44Draw();\n")
e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM44After=new WeakMap();\n")
i("      if(f.card===afM41Kind&&(f.k==='ember_ring'", "      if(f.card===afM44Kind&&f.k==='ability_bolt'&&afM44Flight(f,p))continue;\n")
e("  onCast(u,c){af285Emit('ability_bolt',u,{x0:c.x,x1:u.x,life:this.cast,a:4,b:.4});},",
  "  onCast(u,c){const f=af285Emit('ability_bolt',u,{x0:c.x,x1:u.x,life:this.cast,a:4,b:.4});if(f)afM44Flights.set(f,{u,s:c.data.soul});},")
e("""      af285Effect(u,'ability_burst',friend.x,.54,4,.75);
    }else if(!af285Spirit(u))return;
    soul.claimed=true;""","""      af285Effect(u,'ability_burst',friend.x,.54,4,.75);afM44Store(u,friend,'heal');
    }else{const spirit=af285Spirit(u);if(!spirit)return;afM44Store(u,spirit,'summon');}
    soul.claimed=true;""")
e("||f.card===afM41Kind||f.card===afM43Kind;","||f.card===afM41Kind||f.card===afM43Kind||f.card===afM44Kind;")
e("const labelX=(f.card===afM43Kind","const labelX=(f.card===afM44Kind||f.card===afM43Kind")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
