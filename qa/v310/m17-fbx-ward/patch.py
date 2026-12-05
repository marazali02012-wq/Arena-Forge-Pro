from pathlib import Path
import hashlib,json,sys
src,out=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=src.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='834a89b4019cd57942668b1c22f4f51d31f002446133488d4025293ecb3d1d90'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:150])
 s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('  K.meta=bodyMeta;', '''
  if(K.name==='af37_iskelet_kalkanli'&&R.w?.length===1&&R.w[0].h==='L'&&R.w[0].p.at(-1)?.[0]===138&&R.shd?.c?.[0]===164&&
      !d.some((v,i)=>(i&3)===3&&v&&((i>>2)&511)>=256)){
    const sword=[],shield=[],o=new Uint8ClampedArray(d);
    for(let x=100;x<=139;x++){
      const lo=Math.round(178.5+(x-100)*.55),hi=Math.round(188.4+(x-100)*.51);
      for(let y=lo;y<=hi;y++){const p=(y*512+x)*4;if(o[p+3])sword.push([x,y,p,lo,hi]);}
    }
    for(let y=128;y<=213;y++){
      const x0=y<142?Math.round(148+(142-y)*1.58):y<=178?149:y<=194?149+Math.round((y-178)*.31):153+Math.round((y-194)*.42);
      for(let x=x0;x<=184;x++){const p=(y*512+x)*4;if(o[p+3])shield.push([x,y,p]);}
    }
    if(sword.length>=220&&sword.length<=650&&shield.length>=1600&&shield.length<=2800){
      for(const [x,y,p,lo,hi] of sword){
        d.set(o.subarray(p,p+4),p+1024);d.fill(0,p,p+4);
        const a=((lo-3)*512+x)*4,b=((hi+3)*512+x)*4;
        if(x<=126&&o[a+3]>=169&&o[b+3]>=169){
          const f=(y-lo+3)/(hi-lo+6);
          for(let c=0;c<3;c++)d[p+c]=Math.round((o[a+c]*(1-f)+o[b+c]*f)*.88);
          d[p+3]=Math.min(o[a+3],o[b+3],o[p+3]);
        }
        aB[y*256+x]=d[p+3];
      }
      for(const [x,y,p] of shield){d.set(o.subarray(p,p+4),p+1024);d.fill(0,p,p+4);aB[y*256+x]=0;}
      g.putImageData(new ImageData(d,512,256),0,0);K.img=cv;
      R=K.rig={...R,w:[{...R.w[0],box:[99,177,141,210]},
        {h:'R',t:'shield',p:[[156,175],[164,170],[165,208]],c:[164,170],box:[146,126,186,215]}]};
      K.m17Rigid=[sword.length,shield.length];
    }
  }
''')
i('function m01BladeAxis(R){','const M17_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e('||K.m16Rigid)K.restArm','||K.m16Rigid||K.m17Rigid)K.restArm')
e('||P.m16Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose||P.m15Pose||P.m16Pose);',
  '||P.m16Pose||P.m17Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose||P.m15Pose||P.m16Pose||P.m17Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m17=K.m17Rigid&&!env.dead&&!env.stun&&env.m17&&m01Sample(M17_KEYS[env.m17.k],env.m17.q,3);
  P.m17Pose=m17&&m17[8]>.001?m17:null;
  if(P.m17Pose){
    const w=m17[8],a=R.w[0].p.at(-1),ph=Math.atan2(a[1]-R.hL[1],(a[0]-R.hL[0])*R.f)/D2R+m17[7]-arm[W_]-elb[W_];
    dy=lerp(dy,m17[6]/Hs,w);lean=lerp(lean,m17[7],w);
    phiW=ph+wrap((m17[3]-ph)*D2R)/D2R*w;head=lerp(head,-m17[7]*.24,w);thr=0;
  }
''')
e("  if(u.heroType===afM16Kind)env.m16=afM16Phase(u,env,P);",
  "  if(u.heroType===afM16Kind)env.m16=afM16Phase(u,env,P);\n  if(u.heroType===afM17Kind)env.m17=afM17Phase(u,env,P);")
i('let afM01ArcBudget=0;', (H/'ward.js').read_text()+'\n')
e("  impact(u){af285BoneWall(u,Math.ceil(u.maxHp*.22),2.8);af285Emit('bone_wall',u,{life:.58});},",
 """  impact(u){af285BoneWall(u,Math.ceil(u.maxHp*.22),2.8);
    const f=af285Emit('bone_wall',u,{life:.58});if(f)afM17Walls.set(f,u);
  },""")
i("      if(f.k==='bone_wall'&&f.card===afM16Kind&&afM16DeathFx(f,p))continue;",
 "      if(f.k==='bone_wall'&&f.card===afM17Kind&&afM17Wall(f,p))continue;\n")
e('afM15DrawNormals();afM16DrawNormals();','afM15DrawNormals();afM16DrawNormals();afM17DrawNormals();')
i("   if(u.heroType===afM16Kind&&!ranged&&afM16Normal(u,target))return;","   if(u.heroType===afM17Kind&&!ranged&&afM17Normal(u,target))return;\n")
e("||f.card===afM15Kind;\n  if((swordTitle","||f.card===afM15Kind||f.card===afM17Kind;\n  if((swordTitle")
i("AF285_VFX.label=function(f,p){", '''function afM17CaptionX(pos,half,team){
 const dir=team==='ally'?1:-1,gap=half+Math.max(25,pos.px*.69);
 const back=pos.x-dir*gap,far=pos.x+dir*gap;
 return back>=half+4&&back<=W-half-4?back:far>=half+4&&far<=W-half-4?far:back;
}
''')
e("const labelX=f.card===afM12Kind","const labelX=f.card===afM17Kind?afM17CaptionX(pos,half,f.team):f.card===afM12Kind")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
out.write_text(s);print(hashlib.sha256(out.read_bytes()).hexdigest())
