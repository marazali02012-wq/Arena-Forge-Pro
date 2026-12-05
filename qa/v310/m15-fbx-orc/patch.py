from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='c88763304af96e45f83098791c0e40359db9104f8e1b3564ebfae3b77624c1b0'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:150])
 s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('  K.meta=bodyMeta;', '''
  if(K.name==='af37_ork_savasci'&&R.w?.length===1&&R.w[0].h==='R'&&R.w[0].p.at(-1)?.[0]===215&&
      !d.some((v,i)=>(i&3)===3&&v&&((i>>2)&511)>=256)){
    const edge=[];
    for(let y=105;y<=205;y++){
      const left=y<124?185:y<140?Math.floor(185+(y-124)*.53):y<168?Math.floor(193+(y-140)*.25):y<179?201:197;
      for(let x=left;x<=235;x++){const p=(y*512+x)*4;if(d[p+3])edge.push([x,y,p]);}
    }
    if(edge.length>=1900&&edge.length<=4200){
      for(const [x,y,p] of edge){d.set(d.subarray(p,p+4),p+1024);d.fill(0,p,p+4);aB[y*256+x]=0;}
      g.putImageData(new ImageData(d,512,256),0,0);K.img=cv;
      R=K.rig={...R,w:[{...R.w[0],box:[183,104,236,206]}]};K.m15Rigid=edge.length;
    }
  }
''')
i('function m01BladeAxis(R){','const M15_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e('||K.m14Rigid)K.restArm','||K.m14Rigid||K.m15Rigid)K.restArm')
e('if(P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose);',
  'if(P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose||P.m15Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose||P.m15Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m15=K.m15Rigid&&!env.dead&&!env.stun&&env.m15&&m01Sample(M15_KEYS[env.m15.kind],env.m15.t,3);
  P.m15Pose=m15&&m15[8]>.001?m15:null;
  if(P.m15Pose){
    const w=m15[8],a=R.w[0].p.at(-1),ph=Math.atan2(a[1]-R.hR[1],(a[0]-R.hR[0])*R.f)/D2R+m15[7]-arm[W_]-elb[W_];
    dy=lerp(dy,m15[6]/Hs,w);lean=lerp(lean,m15[7],w);
    phiW=ph+wrap((m15[3]-ph)*D2R)/D2R*w;head=lerp(head,-m15[7]*.30,w);thr=0;
  }
''')
e('  if(u.heroType===afM14Kind)env.m14=afM14Read(u,env,P);','  if(u.heroType===afM14Kind)env.m14=afM14Read(u,env,P);\n  if(u.heroType===afM15Kind)env.m15=afM15Phase(u,env,P);')
i('let afM01ArcBudget=0;', (H/'orc.js').read_text()+'\n')
e("  if(from!==u.x)af285Emit('shadow_dash',u,{x0:from,x1:u.x,life:.28,a:color});",
  """  if(from!==u.x){const f=af285Emit('shadow_dash',u,{x0:from,x1:u.x,life:.28,a:color});
    if(u.heroType===afM15Kind&&f)afM15Owner.set(f,{u,dir:Math.sign(u.x-from)});
  }""")
e("    af285Effect(u,'ability_burst',t.x,.42,1,.82);",
  """    const f=af285Effect(u,'ability_burst',t.x,.42,1,.82);
    afM15Contact.set(u,elapsed);
    if(f)afM15Owner.set(f,{u,dir:Math.sign(t.x-u.x)||af285Dir(u)});""")
i("      if(f.k==='scythe_arc'&&f.card===afM13Kind&&afM13Sweep(f,p))continue;",
 "      if((f.k==='shadow_dash'||f.k==='ability_burst')&&f.card===afM15Kind&&afM15Effect(f,p))continue;\n")
e('afM13NormalDraw();afM14NormalDraw();','afM13NormalDraw();afM14NormalDraw();afM15DrawNormals();')
i("   if(u.heroType===afM14Kind&&!ranged&&afM14Admit(u,target))return;","   if(u.heroType===afM15Kind&&!ranged&&afM15Normal(u,target))return;\n")
e("||f.card===afM14Kind;\n  if((swordTitle","||f.card===afM14Kind||f.card===afM15Kind;\n  if((swordTitle")
e("const labelX=f.card===afM12Kind||f.card===afM13Kind||f.card===afM14Kind?","const labelX=f.card===afM12Kind||f.card===afM13Kind||f.card===afM14Kind||f.card===afM15Kind?")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
