from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='b9084d2c704a52b3a1b7de7d3eae8bbabd898b9fcde1f5d379de8e8777c8b5ca'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M35_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_muhendis_nisanci')K.restArm","||K.name==='af37_muhendis_nisanci'||K.name==='af37_savas_muhendisi')K.restArm")
e('||P.m34Pose)m09Hands(', '||P.m34Pose||P.m35Pose)m09Hands(')
e('||P.m33Pose||P.m34Pose);','||P.m33Pose||P.m34Pose||P.m35Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m35=K.name==='af37_savas_muhendisi'&&K.restArm&&!env.dead&&!env.stun&&env.m35&&m01Sample(M35_KEYS,env.m35.q);
  P.m35Pose=m35&&m35[8]>.001?m35:null;
''')
i('  if(u.heroType===afM34Kind)env.m34=',"  if(u.heroType===afM35Kind)env.m35=afM35Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'blast.js').read_text()+'\n')
i("      if(f.card===afM34Kind&&(f.k", "      if(f.card===afM35Kind&&(f.k==='ability_bolt'||f.k==='ability_burst')&&afM35Draw(f,p))continue;\n")
e("""  onCast(u,c){c.data.land=c.x;c.data.landLane=u.lane;af285Bolt(u,c,this.cast,1,.87);},
  impact(u,c){
    const x=c.data.land;
    af285AreaHit(u,x,.078,.87,true,1,4,c.data.landLane);
    af285Emit('ability_burst',u,{lane:c.data.landLane,x0:x,life:.59,a:1,b:1.3});""","""  onCast(u,c){c.data.land=c.x;c.data.landLane=u.lane;
    const f=af285Bolt(u,c,this.cast,1,.87);if(f)afM35Flights.set(f,{u});},
  impact(u,c){
    const x=c.data.land;
    const hits=af285AreaHit(u,x,.078,.87,true,1,4,c.data.landLane);
    const f=af285Emit('ability_burst',u,{lane:c.data.landLane,x0:x,life:.59,a:1,b:1.3});
    if(f)afM35Blast.set(f,{count:hits.filter(h=>h.dealt>0).length});""")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
