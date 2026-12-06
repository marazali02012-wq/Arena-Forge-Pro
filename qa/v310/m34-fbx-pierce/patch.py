from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='9e1a4444608c5746526b2ed07d58527d34878e621c6652daef551a0eb3865dbb'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M34_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_arbaletci')K.restArm","||K.name==='af37_arbaletci'||K.name==='af37_muhendis_nisanci')K.restArm")
e('||P.m33Pose)m09Hands(', '||P.m33Pose||P.m34Pose)m09Hands(')
e('||P.m31Pose||P.m33Pose);','||P.m31Pose||P.m33Pose||P.m34Pose);')
i("    if(m32&&R.wh===S)th-=",'''    if(P.m34Pose&&R.wh===S&&R.w?.[0]?.c){
      const h=R['h'+S],v=R.w[0].c,angle=angOf(out,FA[i]*6,v[0]-h[0],v[1]-h[1]);
      th+=wrap((R.f===1?0:Math.PI)-angle-th)*P.m34Pose[8];
    }
''')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m34=K.name==='af37_muhendis_nisanci'&&K.restArm&&!env.dead&&!env.stun&&env.m34&&m01Sample(M34_KEYS,env.m34.q);
  P.m34Pose=m34&&m34[8]>.001?m34:null;
  if(P.m34Pose){phiW=NaN;thr=0;}
''')
i('  if(u.heroType===afM33Kind)env.m33=',"  if(u.heroType===afM34Kind)env.m34=afM34Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'pierce.js').read_text()+'\n')
i("      if(f.card===afM33Kind&&(f.k", "      if(f.card===afM34Kind&&(f.k==='ability_bolt'||f.k==='ability_burst')&&afM34Draw(f,p))continue;\n")
e("""  onCast(u,c){af285Bolt(u,c,this.cast,3);},
  impact(u,c){
    const t=c.t;if(!af285ValidTarget(u,t,.36))return;
    af327DealDamage(t,u.atk*1.05,{team:u.team,source:u,key:u.heroType,kind:'af285Pierce',color:'#ffe2a1'});
    af285Effect(u,'ability_burst',t.x,.28,3,.45);""","""  onCast(u,c){const f=af285Bolt(u,c,this.cast,3);if(f)afM34Flights.set(f,{u});},
  impact(u,c){
    const t=c.t;if(!af285ValidTarget(u,t,.36))return;
    const shield=t.absorb||0,armor=af267Armored(t);
    const dmg=af327DealDamage(t,u.atk*1.05,{team:u.team,source:u,key:u.heroType,kind:'af285Pierce',color:'#ffe2a1'});
    const f=af285Effect(u,'ability_burst',t.x,.28,3,.45);
    if(f&&(dmg>0||(t.absorb||0)<shield))afM34Impact.set(f,{armor});""")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
