from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='17030b26f9ceb420a982045d1f9a97109b15800a03e90eb60f23364512dd4e79'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:150])
 s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('  K.meta=bodyMeta;', '''  if(K.name==='af37_buz_sovalyesi'&&R.w?.length===1&&R.w[0].h==='L'&&R.w[0].p.at(-1)?.[0]===186&&
      !d.some((v,i)=>(i&3)===3&&v&&((i>>2)&511)>=256)){
    const sword=[],o=new Uint8ClampedArray(d);
    const band=[[53,140,145],[58,135,149],[63,137,153],[68,142,155],[76,151,168],
      [82,150,175],[88,143,175],[94,141,179],[100,150,178],[106,152,182],
      [114,159,187],[126,168,193],[134,175,197],[146,186,205],[156,192,210],
      [166,198,215],[177,208,219],[184,214,222],[190,220,223]];
    for(let j=1;j<band.length;j++){
      const a=band[j-1],b=band[j];
      for(let x=a[0];x<(j===band.length-1?b[0]+1:b[0]);x++){
        const t=(x-a[0])/(b[0]-a[0]),lo=Math.round(a[1]+(b[1]-a[1])*t),hi=Math.round(a[2]+(b[2]-a[2])*t);
        for(let y=lo;y<=hi;y++){
          const p=(y*512+x)*4,[r,g,b,a]=o.subarray(p,p+4);
          const blade=x>=100||g>r+17&&b>r+26&&g>44;
          if(a&&blade)sword.push([x,y,p,lo,hi]);
        }
      }
    }
    if(sword.length>=850&&sword.length<=2800){
      for(const [x,y,p,lo,hi] of sword){
        d.set(o.subarray(p,p+4),p+1024);d.fill(0,p,p+4);
        if((x>=98&&x<=123)||(x>=148&&x<=180)){
          const av=((lo-6)*512+x)*4,bv=((hi+6)*512+x)*4;
          const aa=o[av+3],ba=o[bv+3];
          const left=x<=123,edge=left?183+(x-113)*.71:hi;
          const bridge=aa>145&&ba>145||(left?aa>180&&y<edge:ba>180&&x<176&&y>lo+3);
          if(bridge){
            const f=(y-lo+6)/(hi-lo+12),a=aa>145?av:bv,b=ba>145?bv:av;
            for(let c=0;c<3;c++)d[p+c]=Math.round((Math.min(o[a+c],c===0?105:130)*(1-f)+Math.min(o[b+c],c===0?105:130)*f)*.79);
            d[p+3]=Math.min(o[a+3],o[b+3],o[p+3]);
          }
        }
        aB[y*256+x]=d[p+3];
      }
      g.putImageData(new ImageData(d,512,256),0,0);K.img=cv;
      R=K.rig={...R,w:[{...R.w[0],box:[52,132,192,225]}]};K.m18Rigid=sword.length;
    }
  }
''')
i('function m01BladeAxis(R){','const M18_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e('||K.m17Rigid)K.restArm','||K.m17Rigid||K.m18Rigid)K.restArm')
e('||P.m17Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose||P.m15Pose||P.m16Pose||P.m17Pose);',
  '||P.m17Pose||P.m18Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose||P.m15Pose||P.m16Pose||P.m17Pose||P.m18Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m18=K.m18Rigid&&!env.dead&&!env.stun&&env.m18&&m01Sample(M18_KEYS[env.m18.k],env.m18.q,3);
  P.m18Pose=m18&&m18[8]>.001?m18:null;
  if(P.m18Pose){
    const w=m18[8],a=R.w[0].p.at(-1),ph=Math.atan2(a[1]-R.hL[1],(a[0]-R.hL[0])*R.f)/D2R+m18[7]-arm[W_]-elb[W_];
    dy=lerp(dy,m18[6]/Hs,w);lean=lerp(lean,m18[7],w);
    phiW=ph+wrap((m18[3]-ph)*D2R)/D2R*w;head=lerp(head,-m18[7]*.24,w);thr=0;
  }
''')
e('  if(u.heroType===afM17Kind)env.m17=afM17Phase(u,env,P);','  if(u.heroType===afM17Kind)env.m17=afM17Phase(u,env,P);\n  if(u.heroType===afM18Kind)env.m18=afM18Phase(u,env,P);')
i('let afM01ArcBudget=0;', (H/'ice.js').read_text()+'\n')
i("      if(f.k==='bone_wall'&&f.card===afM17Kind&&afM17Wall(f,p))continue;",
 "      if(f.k==='frost_ridge'&&f.card===afM18Kind&&afM18Ridge(f,p))continue;\n")
e("const labelX=f.card===afM17Kind?", "const labelX=f.card===afM18Kind?afM17CaptionX(pos,half,f.team):f.card===afM17Kind?")
e('afM16DrawNormals();afM17DrawNormals();','afM16DrawNormals();afM17DrawNormals();afM18DrawNormals();')
i("   if(u.heroType===afM17Kind&&!ranged&&afM17Normal(u,target))return;","   if(u.heroType===afM18Kind&&!ranged&&afM18Normal(u,target))return;\n")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
