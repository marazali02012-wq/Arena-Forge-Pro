from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='c5e826ca4ff9a78a4c9d9993688d97dfa1a3156b6d032179ee515cb5f32d0443'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M32_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_buz_elementali')K.restArm","||K.name==='af37_buz_elementali'||K.name==='af37_kesifci')K.restArm")
i("    const m03=P.m03Grip;",'''    const m32=P.m32Grip;
    if(m32){
      const bow=R.wh===S,h=R['h'+S],prior=apply(out,FA[i]*6,h[0],h[1]),w=m32[5];
      const x=h[0]+R.f*(bow?m32[1]*24:m32[3]*27+11);
      const y=h[1]-(bow?m32[2]*55:m32[4]*53);
      const ik=armIK(K,out,i,[lerp(prior[0],x,w),lerp(prior[1],y,w)]);
      mulRot(out,UA[i]*6,out,CHEST*6,R['s'+S][0],R['s'+S][1],ik[0]);
      mulRot(out,FA[i]*6,out,UA[i]*6,R['e'+S][0],R['e'+S][1],ik[1]);
    }
''')
i("    if(m03&&R.wh===S)th-=","    if(m32&&R.wh===S)th-=Math.atan2(out[FA[i]*6+1],out[FA[i]*6])*m32[5]*.77;\n")
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m32=K.name==='af37_kesifci'&&K.restArm&&!env.dead&&!env.stun&&env.m32&&m01Sample(M32_KEYS,env.m32.q);
  P.m32Grip=m32&&m32[5]>.001?m32:null;
  if(P.m32Grip){phiW=NaN;thr=0;}
''')
i('  if(u.heroType===afM31Kind)env.m31=',"  if(u.heroType===afM32Kind)env.m32=afM32Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'scout.js').read_text()+'\n')
i("      if(f.card===afM31Kind&&(f.k", "      if(f.card===afM32Kind&&(f.k==='scout_arrow'||f.k==='scout_mark')&&afM32Draw(f,p))continue;\n")
e("""  onCast(u,c){af285Emit('scout_arrow',u,{x1:c.x,life:this.cast});},""","""  onCast(u,c){const f=af285Emit('scout_arrow',u,{x1:c.x,life:this.cast});if(f)afM32Flights.set(f,{u});},""")
e("""      af285Emit('scout_mark',u,{x0:t.x,a:t.uid,life:3});""","""      const f=af285Emit('scout_mark',u,{x0:t.x,a:t.uid,life:3});if(f)afM32Marks.set(f,{t,u});""")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
