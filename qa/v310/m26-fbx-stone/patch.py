from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='d95e6a781e7c181d8e01ecfe1f994d2cb87d72aa253d36194bf98550c02dfaba'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a)
 s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M26_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e('||K.m21Rigid)K.restArm','||K.m21Rigid||K.name===\'af37_tas_devi\')K.restArm')
e('||P.m21Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose||P.m15Pose||P.m16Pose||P.m17Pose||P.m18Pose||P.m19Pose||P.m20Pose||P.m21Pose);',
  '||P.m21Pose||P.m26Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose||P.m15Pose||P.m16Pose||P.m17Pose||P.m18Pose||P.m19Pose||P.m20Pose||P.m21Pose||P.m26Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m26=K.name==='af37_tas_devi'&&K.restArm&&!env.dead&&!env.stun&&env.m26&&m01Sample(M26_KEYS[env.m26.k],env.m26.q);
  P.m26Pose=m26&&m26[8]>.001?m26:null;
  if(P.m26Pose){
    const w=m26[8];
    dy=lerp(dy,m26[6]/Hs,w);lean=lerp(lean,m26[7],w);head=lerp(head,-m26[7]*.31,w);thr=0;
  }
''')
i('  if(u.heroType===afM21Kind)env.m21=',"  if(u.heroType===afM26Kind)env.m26=afM26Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'stone.js').read_text()+'\n')
i("      if(f.card===afM25Kind&&f.k==='lib'", "      if(f.card===afM26Kind&&f.k==='lib'&&afM26Draw(f,p))continue;\n")
e("const labelX=(f.card===afM25Kind||","const labelX=(f.card===afM26Kind||f.card===afM25Kind||")
e("""    for(const {v} of af285AreaHit(u,u.x,.12,.78,true,3)){
      af285Knock(u,v,.044);
      af285Stun(u,v,.42);
    }
    af285LibEmit(u,'fx_earth_burst',u.x,u.lane,.56,2,11,1.36);""","""    const hit=[];
    for(const {v,dealt} of af285AreaHit(u,u.x,.12,.78,true,3)){
      if(dealt>0)hit.push([v,v.x]);
      af285Knock(u,v,.044);
      af285Stun(u,v,.42);
    }
    const f=af285LibEmit(u,'fx_earth_burst',u.x,u.lane,.56,2,11,1.36);if(f)afM26Fx.set(f,{hit});""")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
