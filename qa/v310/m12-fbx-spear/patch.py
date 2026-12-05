from pathlib import Path
import hashlib,json,sys
src,dst=map(Path,sys.argv[1:]);raw=src.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='a9a97a7320f4f08210fadb3f1ac3851a13b4862ad54ea6d705eae7f5205a481d'
H=Path(__file__).parent
def e(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b,1);ed.append((a,b))
def inject(a,b):e(a,b+a)
inject('  K.meta=bodyMeta;', '''
  // M12 original sprite: isolate the two exposed spear segments without painting over the palm.
  if(K.name==='af37_dovus_ustasi_ii'&&R.w?.length===1&&R.w[0].p.at(-1)?.[0]===198&&R.w[0].h==='R'&&
     !d.some((v,i)=>(i&3)===3&&v&&((i>>2)&511)>=256)){
    const pieces=[];
    for(let y=46;y<=225;y++){
      if(y>=147&&y<=166)continue;
      const lo=y<=143?168:y<=146?174:y<=221?147:y===222?148:y===223?149:y===224?150:153;
      for(let x=lo;x<=207;x++){
        const l=(y*512+x)*4;
        if(d[l+3])pieces.push([x,y,l]);
      }
    }
    if(pieces.length>=850&&pieces.length<=2400){
      for(const [x,y,l] of pieces){d.set(d.subarray(l,l+4),l+1024);d.fill(0,l,l+4);aB[y*256+x]=0;}
      g.putImageData(new ImageData(d,512,256),0,0);K.img=cv;
      R=K.rig={...R,hR:[174,155],w:[{...R.w[0],p:[[152,225],[174,155],[198,48]],box:[146,46,209,229]}]};K.m12RigidPixels=pieces.length;
    }
  }
''')
inject('function m01BladeAxis(R){','const M12_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e('||K.name==="af37_dovus_ustasi")K.restArm','||K.name==="af37_dovus_ustasi"||K.m12RigidPixels)K.restArm')
e('if(P.m09Pose||P.m10Pose||P.m11Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose);','if(P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose);')
inject("  const m10=K.name==='af37_kizil_duellocu'",'''  const m12=K.m12RigidPixels&&!env.dead&&!env.stun&&env.m12&&m01Sample(M12_KEYS[env.m12.kind],env.m12.t,3);
  P.m12Pose=m12&&m12[8]>.001?m12:null;
  if(P.m12Pose){
    const w=m12[8],a=R.w[0].p.at(-1),ph=Math.atan2(a[1]-R.hR[1],(a[0]-R.hR[0])*R.f)/D2R+lean-arm[W_]-elb[W_];
    dy=lerp(dy,m12[6]/Hs,w);lean=lerp(lean,m12[7],w);
    phiW=ph+wrap((m12[3]-ph)*D2R)/D2R*w;thr=0;
  }
''')
e('  const P=af285PoseOf(u),r=afM01HitVisual.get(u);','  const P=af285PoseOf(u),r=afM01HitVisual.get(u);\n  if(u.heroType===afM12Kind)env.m12=afM12Pose(u,env,P);')
inject('let afM01ArcBudget=0;', (H/'spear.js').read_text()+'\n')
e("    af285Emit('spear_pierce',u,{x1:t.x+dir*.012,life:.22});","""    const motion={first:elapsed,target:t,reach,second:0};afM12Moves.set(u,motion);
    const f=af285Emit('spear_pierce',u,{x1:t.x+dir*.012,life:.22});
    afM12Effects.set(f,{u,t,second:false,origin:null});""")
e("      af285Emit('spear_pierce',u,{x1:second.x+dir*.014,life:.26});","""      motion.second=elapsed;
      const f=af285Emit('spear_pierce',u,{x1:second.x+dir*.014,life:.26});
      afM12Effects.set(f,{u,t:second,second:true,origin:null});""")
e("      if(!afM11RiposteDraw(f,p)&&","      if(f.k==='spear_pierce'&&f.card===afM12Kind&&afM12Draw(f,p))continue;\n      if(!afM11RiposteDraw(f,p)&&")
e("||f.card==='af37_dovus_ustasi';\n  if((swordTitle","||f.card==='af37_dovus_ustasi'||f.card==='af37_dovus_ustasi_ii';\n  if((swordTitle")
e("  afM10ActiveSeals();afM10NormalCuts();afM11DrawContacts();","  afM10ActiveSeals();afM10NormalCuts();afM11DrawContacts();afM12NormalDraw();")
i="   let key=['bow','bullet'].includes(style)?'sparks_light'"
inject(i,"   if(u.heroType===afM12Kind&&!ranged&&afM12Normal(u,target))return;\n")
e("  const labelX=f.card==='af37_kilicli_asker'?pos.x-","  const labelX=f.card===afM12Kind?pos.x-(f.team==='ally'?1:-1)*Math.max(half+8,pos.px*.83):f.card==='af37_kilicli_asker'?pos.x-")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
dst.write_text(s);print(hashlib.sha256(dst.read_bytes()).hexdigest())
