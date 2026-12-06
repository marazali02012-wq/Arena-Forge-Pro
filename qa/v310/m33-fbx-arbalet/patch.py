from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='78c34353245c9381636c411caa75f111e4d0c404eb70c8ec895e39dcf3c1117f'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M33_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_kesifci')K.restArm","||K.name==='af37_kesifci'||K.name==='af37_arbaletci')K.restArm")
e('||P.m31Pose)m09Hands(', '||P.m31Pose||P.m33Pose)m09Hands(')
e('||P.m30Pose||P.m31Pose);','||P.m30Pose||P.m31Pose||P.m33Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m33=K.name==='af37_arbaletci'&&K.restArm&&!env.dead&&!env.stun&&env.m33&&m01Sample(M33_KEYS,env.m33.q);
  P.m33Pose=m33&&m33[8]>.001?m33:null;
  if(P.m33Pose){phiW=NaN;thr=0;}
''')
i('  if(u.heroType===afM32Kind)env.m32=',"  if(u.heroType===afM33Kind)env.m33=afM33Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'bolt.js').read_text()+'\n')
i("      if(f.card===afM32Kind&&(f.k", "      if(f.card===afM33Kind&&(f.k==='bolt'||f.k==='bolt_hit')&&afM33Draw(f,p))continue;\n")
e("""    if(t1){af285Dmg(u,t1,u.atk*.85,true,'#f7e3b5');af285Emit('bolt_hit',u,{x0:t1.x,life:.4});}""","""    if(t1){const abs=t1.absorb||0,hp=af285Dmg(u,t1,u.atk*.85,true,'#f7e3b5');
      const f=af285Emit('bolt_hit',u,{x0:t1.x,life:.4});
      if(f&&(hp>0||(t1.absorb||0)<abs))afM33Hits.set(f,{hp,push:0});}""")
e("""      af285Dmg(u,t2,u.atk*.70,true,'#f7e3b5');af285Knock(u,t2,.014);af285Delay(u,t2,.22);
      af285Emit('bolt_hit',u,{x0:t2.x,life:.45,a:1});""","""      const abs=t2.absorb||0,hp=af285Dmg(u,t2,u.atk*.70,true,'#f7e3b5'),before=t2.x;af285Knock(u,t2,.014);af285Delay(u,t2,.22);
      const f=af285Emit('bolt_hit',u,{x0:t2.x,life:.45,a:1}),push=Math.abs(t2.x-before);
      if(f&&(hp>0||(t2.absorb||0)<abs||push>1e-5))afM33Hits.set(f,{hp,push});""")
e("""    af285Emit('bolt',u,{x1:c.x,life:this.cast});
    af285Emit('bolt',u,{x1:c.x,life:this.cast+.09,a:1});""","""    const a=af285Emit('bolt',u,{x1:c.x,life:this.cast});
    const b=af285Emit('bolt',u,{x1:c.x,life:this.cast+.09,a:1});
    if(a)afM33Flights.set(a,{u});if(b)afM33Flights.set(b,{u});""")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
