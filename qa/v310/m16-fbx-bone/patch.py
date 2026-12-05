from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='aaeeeeb1e2a3c6e0b7f0550bfbeea7557de1fe62df460a78cf8e4fb6d23bde43'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:150])
 s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('  K.meta=bodyMeta;', '''
  if(K.name==='af37_iskelet_savasci'&&R.w?.length===1&&R.w[0].h==='L'&&R.w[0].p.at(-1)?.[0]===71&&
      !d.some((v,i)=>(i&3)===3&&v&&((i>>2)&511)>=256)){
    const blade=[];
    for(let y=120;y<=174;y++){
      const right=y<150?83:y<161?84:y<169?86:88;
      for(let x=64;x<=right;x++){const p=(y*512+x)*4;if(d[p+3])blade.push([x,y,p]);}
    }
    if(blade.length>=420&&blade.length<=1150){
      for(const [x,y,p] of blade){d.set(d.subarray(p,p+4),p+1024);d.fill(0,p,p+4);aB[y*256+x]=0;}
      g.putImageData(new ImageData(d,512,256),0,0);K.img=cv;
      R=K.rig={...R,w:[{...R.w[0],box:[63,119,90,175]}]};K.m16Rigid=blade.length;
    }
  }
''')
i('function m01BladeAxis(R){','const M16_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e('||K.m15Rigid)K.restArm','||K.m15Rigid||K.m16Rigid)K.restArm')
e('||P.m15Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose||P.m15Pose);',
  '||P.m15Pose||P.m16Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose||P.m15Pose||P.m16Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m16=K.m16Rigid&&!env.dead&&!env.stun&&Number.isFinite(env.m16)&&m01Sample(M16_KEYS,env.m16,3);
  P.m16Pose=m16&&m16[8]>.001?m16:null;
  if(P.m16Pose){
    const w=m16[8],a=R.w[0].p.at(-1),ph=Math.atan2(a[1]-R.hL[1],(a[0]-R.hL[0])*R.f)/D2R+m16[7]-arm[W_]-elb[W_];
    dy=lerp(dy,m16[6]/Hs,w);lean=lerp(lean,m16[7],w);
    phiW=ph+wrap((m16[3]-ph)*D2R)/D2R*w;head=lerp(head,-m16[7]*.25,w);thr=0;
  }
''')
e('  if(u.heroType===afM15Kind)env.m15=afM15Phase(u,env,P);','  if(u.heroType===afM15Kind)env.m15=afM15Phase(u,env,P);\n  if(u.heroType===afM16Kind)env.m16=afM16Phase(u,env,P);')
i('let afM01ArcBudget=0;', (H/'bone.js').read_text()+'\n')
e("    af285Emit('bone_wall',u,{x0:t.x,life:.44});",
  """    const fx=af285Emit('bone_wall',u,{x0:t.x,life:.44});
    if(fx)afM16Bone.set(fx,{u,x:u.x,d:Math.sign(t.x-u.x)||af285Dir(u)});""")
i("      if((f.k==='shadow_dash'||f.k==='ability_burst')&&f.card===afM15Kind&&afM15Effect(f,p))continue;",
 "      if(f.k==='bone_wall'&&f.card===afM16Kind&&afM16DeathFx(f,p))continue;\n")
e('afM14NormalDraw();afM15DrawNormals();','afM14NormalDraw();afM15DrawNormals();afM16DrawNormals();')
i("   if(u.heroType===afM15Kind&&!ranged&&afM15Normal(u,target))return;","   if(u.heroType===afM16Kind&&!ranged&&afM16Normal(u,target))return;\n")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
