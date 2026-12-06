from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='e51391c7b10d31d16c4ab11d775fc679db2d7ffe37cf527994d92ed6a4613d91'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M31_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_ates_elementali')K.restArm","||K.name==='af37_ates_elementali'||K.name==='af37_buz_elementali')K.restArm")
e('||P.m30Pose)m09Hands(', '||P.m30Pose||P.m31Pose)m09Hands(')
e('||P.m28Pose||P.m30Pose);','||P.m28Pose||P.m30Pose||P.m31Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m31=K.name==='af37_buz_elementali'&&K.restArm&&!env.dead&&!env.stun&&env.m31&&m01Sample(M31_KEYS,env.m31.q);
  P.m31Pose=m31&&m31[8]>.001?m31:null;
''')
i('  if(u.heroType===afM30Kind)env.m30=',"  if(u.heroType===afM31Kind)env.m31=afM31Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'ice.js').read_text()+'\n')
i("      if(f.card===afM30Kind&&f.k==='flame_wall'", "      if(f.card===afM31Kind&&(f.k==='frost_wave'||f.k==='ice_shatter')&&afM31Draw(f,p))continue;\n")
e("""  onCast(u){af285Emit('frost_wave',u,{x1:u.x+af285Dir(u)*.115,life:this.cast+.2});},
  impact(u){""","""  onCast(u){const f=af285Emit('frost_wave',u,{x1:u.x+af285Dir(u)*.115,life:this.cast+.2});if(f)afM31Waves.add(f);},
  impact(u,c){""")
i("      const brittle=(v.slowUntil||0)>elapsed||af264Rooted(v);", "      let lockVfx=false;\n")
e("""if(af264Root(v,.7)){af285Emit('ice_shatter',u,{x0:v.x,life:.7});}""","""if(af264Root(v,.7)){const f=af285Emit('ice_shatter',u,{x0:v.x,life:.7});if(f){afM31Hits.set(f,'lock');afM31Ends.set(f,v._af264RootUntil);lockVfx=true;if(c)afM31Impacts.add(c);}}""")
e("""        af285Emit('ice_shatter',u,{x0:v.x,life:.32});""","""        const f=af285Emit('ice_shatter',u,{x0:v.x,life:.32});if(f){afM31Hits.set(f,lockVfx?'covered':'cold');}""")
i("    if(f&&u.heroType===afM30Kind&&e.s===5", "    if(f&&u.heroType===afM31Kind&&e.s===23&&c&&afM31Impacts.has(c))afM31Sheets.add(f);\n")
i("  if(f.card===afM30Kind&&f.a===5", "  if(f.card===afM31Kind&&f.a===23&&!af285Lite()&&afM31Sheets.has(f))return;\n")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
