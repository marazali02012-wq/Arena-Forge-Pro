from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='13d0807bb88ddc70fc97d040195436535aaf6e1d0d6204c57aed0e9d91bb517c'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:200])
 s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('  K.meta=bodyMeta;', '''
  if(K.name==='af37_samuray'&&R.w?.length===2&&R.w[0].h==='L'&&R.w[0].p.at(-1)?.[0]===165&&R.w[1].h==='R'&&
      !d.some((v,i)=>(i&3)===3&&v&&((i>>2)&511)>=256)){
    const katana=[],knife=[],org=new Uint8ClampedArray(d);
    for(let x=91;x<=173;x++){
      const top=174.5+(x-91)*.512,end=top+13*Math.pow(1-(x-91)/86,.66)+1;
      for(let y=Math.floor(top);y<=Math.ceil(end);y++){
       const p=(y*512+x)*4;if(!org[p+3])continue;
       katana.push([x,y,p,Math.floor(top)-4,Math.ceil(end)+4]);
      }
    }
    for(let y=156;y<=182;y++)for(let x=176;x<=207;x++){
      const p=(y*512+x)*4;if(org[p+3])knife.push([x,y,p]);
    }
    if(katana.length>=700&&katana.length<=1900&&knife.length>=140&&knife.length<=600){
      for(const [x,y,p,a,b] of katana){
        d.set(org.subarray(p,p+4),p+1024);d.fill(0,p,p+4);
        const pa=(a*512+x)*4,pb=(b*512+x)*4;
        // Reconstruct adjacent armor only behind the original opaque blade;
        // preserve true gaps between the legs and all visible face/armor pixels.
        if(x<=152&&org[pa+3]>=130&&org[pb+3]>=130){
          const f=(y-a)/(b-a);for(let c=0;c<3;c++)d[p+c]=Math.round((org[pa+c]*(1-f)+org[pb+c]*f)*.79);
          d[p+3]=Math.min(org[pa+3],org[pb+3],org[p+3]);
        }
        aB[y*256+x]=d[p+3];
      }
      for(const [x,y,p] of knife){d.set(org.subarray(p,p+4),p+1024);d.fill(0,p,p+4);aB[y*256+x]=0;}
      g.putImageData(new ImageData(d,512,256),0,0);K.img=cv;
      R=K.rig={...R,hL:[71,161],w:[{...R.w[0],p:[[59,157],[71,161],[169,221]],box:[90,173,175,226]},
        {...R.w[1],p:[[170,162],[200,177]],box:[175,155,209,184]}]};K.m14Rigid=[katana.length,knife.length];
    }
  }
''')
i('function m01BladeAxis(R){','const M14_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e('||K.m13RigidPixels)K.restArm','||K.m13RigidPixels||K.m14Rigid)K.restArm')
e('if(P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose);',
  'if(P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m14=K.m14Rigid&&!env.dead&&!env.stun&&env.m14&&m01Sample(M14_KEYS[env.m14.kind],env.m14.t,3);
  P.m14Pose=m14&&m14[8]>.001?m14:null;
  if(P.m14Pose){const w=m14[8];dy=lerp(dy,m14[6]/Hs,w);lean=lerp(lean,m14[7],w);thr=0;}
''')
e('  P.wt[W_]=thr*Hs;', '''  P.wt[W_]=thr*Hs;
  if(P.m14Pose){
    for(let i=0;i<2;i++){
      const h=i?R.hR:R.hL,p=R.w[i].p.at(-1),
        base=Math.atan2(p[1]-h[1],(p[0]-h[0])*R.f)/D2R+lean-arm[i]-elb[i];
      P.phi[i]=base+wrap((m14[i?9:3]-base)*D2R)/D2R*m14[8];
    }
  }''')
e('  if(u.heroType===afM13Kind)env.m13=afM13Phase(u,env,P);','  if(u.heroType===afM13Kind)env.m13=afM13Phase(u,env,P);\n  if(u.heroType===afM14Kind)env.m14=afM14Read(u,env,P);')
i('let afM01ArcBudget=0;', (H/'guards.js').read_text()+'\n')
e("  af285LibEmit(tgt,'fx_ice_slash',att.x,tgt.lane,.44,3,9,1.1);","""  const spark=af285LibEmit(tgt,'fx_ice_slash',att.x,tgt.lane,.44,3,9,1.1);
  if(tgt.heroType===afM14Kind){afM14At.set(tgt,elapsed);if(spark)afM14Hits.set(spark,{u:tgt,t:att,origin:null});}""")
i("  if(f.card==='afn_alize_bicakli'&&name==='fx_ice_slash'&&afM05WindContact(f,p,c))return;","  if(f.card===afM14Kind&&name==='fx_ice_slash')afM14CounterFX(f,p,c);\n")
e('afM12NormalDraw();afM13NormalDraw();','afM12NormalDraw();afM13NormalDraw();afM14NormalDraw();')
i("   if(u.heroType===afM13Kind&&!ranged&&afM13Normal(u,target))return;","   if(u.heroType===afM14Kind&&!ranged&&afM14Admit(u,target))return;\n")
e("||f.card===afM13Kind;\n  if((swordTitle","||f.card===afM13Kind||f.card===afM14Kind;\n  if((swordTitle")
e("const labelX=f.card===afM12Kind||f.card===afM13Kind?","const labelX=f.card===afM12Kind||f.card===afM13Kind||f.card===afM14Kind?")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
