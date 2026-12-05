from pathlib import Path
import sys,hashlib,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='d0532c8377f264cd20170ee1ce811b7319981ba2370cec3d7d7c93b4a3d23179'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:190]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M27_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_tas_devi')K.restArm","||K.name==='af37_tas_devi'||K.name==='af37_kristal_golem')K.restArm")
e('||P.m26Pose)m09Hands(', '||P.m26Pose||P.m27Pose)m09Hands(')
e('||P.m21Pose||P.m26Pose);','||P.m21Pose||P.m26Pose||P.m27Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m27=K.name==='af37_kristal_golem'&&K.restArm&&!env.dead&&!env.stun&&env.m27&&m01Sample(M27_KEYS[env.m27.k],env.m27.q);
  P.m27Pose=m27&&m27[8]>.001?m27:null;
  if(P.m27Pose){
    P.m27Pose[8]*=env.m27.w??1;
    const w=m27[8];dy=lerp(dy,m27[6]/Hs,w);lean=lerp(lean,m27[7],w);head=lerp(head,-m27[7]*.20,w);thr=0;
  }
''')
i('  if(u.heroType===afM26Kind)env.m26=',"  if(u.heroType===afM27Kind)env.m27=afM27Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'crystal.js').read_text()+'\n')
i("      if(f.card===afM26Kind&&f.k==='lib'", "      if(f.card===afM27Kind&&f.k==='ability_burst'&&afM27Draw(f,p))continue;\n")
e("const labelX=(f.card===afM26Kind||","const labelX=(f.card===afM27Kind||f.card===afM26Kind||")
e("""    u._af285CrystalUntil=elapsed+3.5;
    af285Effect(u,'ability_burst',u.x,.46,0,.6);""","""    u._af285CrystalUntil=elapsed+3.5;
    const f=af285Effect(u,'ability_burst',u.x,.46,0,.6);if(f)afM27Fx.set(f,{k:'set'});""")
e("""    af285AreaHit(u,u.x,.09,.75,false,0);
    af285Effect(u,'ability_burst',u.x,.55,0,1.18);""","""    af285AreaHit(u,u.x,.09,.75,false,0);
    afM27Snap.set(u,elapsed);
    const f=af285Effect(u,'ability_burst',u.x,.55,0,1.18);if(f)afM27Fx.set(f,{k:'break'});""")
e("  const sx=(frame%M.cols)*M.fw,sy=Math.floor(frame/M.cols)*M.fh;\n  ctx.globalAlpha=gift?(gift.main?.61:.47):u.hp>0?.72:.5; // retain native crack frames", """  let crystalFade=1;
  if(u.heroType===afM27Kind&&!af285Lite()&&!live&&u._af285DomeB>0){
    const snap=afM27Snap.get(u),dt=Math.max(0,elapsed-u._af285DomeB);
    if(snap!=null&&snap>=t0)crystalFade=.37*Math.max(0,1-dt/.16);
    else if(u.hp>0&&u.absorbUntil<=elapsed){frame=7;crystalFade=Math.max(0,1-dt/.42);}
  }
  const sx=(frame%M.cols)*M.fw,sy=Math.floor(frame/M.cols)*M.fh;
  ctx.globalAlpha=(gift?(gift.main?.61:.47):u.hp>0?.72:.5)*crystalFade; // native crack frames where still needed""")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
