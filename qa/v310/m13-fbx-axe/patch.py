from pathlib import Path
import hashlib,json,sys
a,b=map(Path,sys.argv[1:]);raw=a.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='bcff2bf18dd7520e9a043bbee8e517fc1e5b82ce389589d1a91852eb78d90284'
H=Path(__file__).parent
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a)
 s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('  K.meta=bodyMeta;', '''
  if(K.name==='af37_elit_kadin_savasci'&&R.w?.length===1&&R.w[0].c?.[0]===210&&R.w[0].h==='R'&&
      !d.some((v,i)=>(i&3)===3&&v&&((i>>2)&511)>=256)){
    // Keep hand under the weapon; only distal exposed haft and patterned steel head move.
    const edge=[];
    for(let y=104;y<=174;y++)
      for(let x=(y<=137?173:y<=145?176:181);x<=227;x++){
        const p=(y*512+x)*4;if(d[p+3])edge.push([x,y,p]);
      }
    if(edge.length>=1300&&edge.length<=2900){
      for(const [x,y,p] of edge){d.set(d.subarray(p,p+4),p+1024);d.fill(0,p,p+4);aB[y*256+x]=0;}
      g.putImageData(new ImageData(d,512,256),0,0);K.img=cv;
      R=K.rig={...R,hR:[169,150],w:[{...R.w[0],box:[172,102,229,176]}]};K.m13RigidPixels=edge.length;
    }
  }
''')
i('function m01BladeAxis(R){','const M13_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e('||K.m12RigidPixels)K.restArm','||K.m12RigidPixels||K.m13RigidPixels)K.restArm')
e('if(P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose);',
  'if(P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m13=K.m13RigidPixels&&!env.dead&&!env.stun&&env.m13&&m01Sample(M13_KEYS[env.m13.kind],env.m13.t,3);
  P.m13Pose=m13&&m13[8]>.001?m13:null;
  if(P.m13Pose){
    const w=m13[8],a=R.w[0].c,ph=Math.atan2(a[1]-R.hR[1],(a[0]-R.hR[0])*R.f)/D2R+lean-arm[W_]-elb[W_];
    dy=lerp(dy,m13[6]/Hs,w);lean=lerp(lean,m13[7],w);
    phiW=ph+wrap((m13[3]-ph)*D2R)/D2R*w;thr=0;
  }
''')
e("  if(u.heroType===afM12Kind)env.m12=afM12Pose(u,env,P);","  if(u.heroType===afM12Kind)env.m12=afM12Pose(u,env,P);\n  if(u.heroType===afM13Kind)env.m13=afM13Phase(u,env,P);")
i('let afM01ArcBudget=0;', (H/'axe.js').read_text()+'\n')
e("    af285Emit('scythe_arc',u,{x1:u.x+dir*.07,life:.42});","""    afM13SpecialHit.set(u,elapsed);
    const arc=af285Emit('scythe_arc',u,{x1:u.x+dir*.07,life:.42});
    afM13Affected.set(arc,{u,victims,anchor:null,points:[]});""")
i("      if(f.k==='spear_pierce'&&f.card===afM12Kind&&afM12Draw(f,p))continue;","      if(f.k==='scythe_arc'&&f.card===afM13Kind&&afM13Sweep(f,p))continue;\n")
e('afM11DrawContacts();afM12NormalDraw();','afM11DrawContacts();afM12NormalDraw();afM13NormalDraw();')
i("   if(u.heroType===afM12Kind&&!ranged&&afM12Normal(u,target))return;","   if(u.heroType===afM13Kind&&!ranged&&afM13Normal(u,target))return;\n")
e("||f.card==='af37_dovus_ustasi_ii';\n  if((swordTitle","||f.card==='af37_dovus_ustasi_ii'||f.card===afM13Kind;\n  if((swordTitle")
e("const labelX=f.card===afM12Kind?","const labelX=f.card===afM12Kind||f.card===afM13Kind?")
z=s
for x,y in reversed(ed):z=z.replace(y,x,1)
assert z.encode()==raw
b.write_text(s);print(hashlib.sha256(b.read_bytes()).hexdigest())
