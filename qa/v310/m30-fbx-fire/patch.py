from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='147b565bf7dcd7470982302e2b0a513a90c20bdef850621a6bf4921a17fd0d5a'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M30_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_lav_golemi')K.restArm","||K.name==='af37_lav_golemi'||K.name==='af37_ates_elementali')K.restArm")
e('||P.m28Pose)m09Hands(', '||P.m28Pose||P.m30Pose)m09Hands(')
e('||P.m27Pose||P.m28Pose);','||P.m27Pose||P.m28Pose||P.m30Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m30=K.name==='af37_ates_elementali'&&K.restArm&&!env.dead&&!env.stun&&env.m30&&m01Sample(M30_KEYS,env.m30.q);
  P.m30Pose=m30&&m30[8]>.001?m30:null;
''')
i('  if(u.heroType===afM27Kind)env.m27=',"  if(u.heroType===afM30Kind)env.m30=afM30Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'fire.js').read_text()+'\n')
i("      if(f.card===afM29Kind&&f.k==='lib'", "      if(f.card===afM30Kind&&f.k==='flame_wall'&&afM30Draw(f,p))continue;\n")
e("""  onCast(u){af285Emit('flame_wall',u,{x1:u.x+af285Dir(u)*.115,life:this.cast+.25});},""","""  onCast(u,c){const f=af285Emit('flame_wall',u,{x1:u.x+af285Dir(u)*.115,life:this.cast+.25});if(f&&!af285Lite()&&c&&afp298Img(5)?.naturalWidth){afM30Local.add(f);afM30Casts.add(c);}},""")
i("    if(f&&pool&&e.s===24)afM28SheetPool.set(f,pool);","    if(f&&u.heroType===afM30Kind&&e.s===5&&c&&afM30Casts.has(c))afM30Sheet.add(f);\n")
i("  if(f.card===afM28Kind&&f.a===24&&!af285Lite()","  if(f.card===afM30Kind&&f.a===5&&!af285Lite()&&afM30Sheet.has(f))return;\n")
e("const labelX=(f.card===afM29Kind||","const labelX=(f.card===afM30Kind||f.card===afM29Kind||")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
