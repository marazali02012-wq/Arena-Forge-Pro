from pathlib import Path
import hashlib,sys,json
a,b=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=a.read_bytes();s=raw.decode()
assert hashlib.sha256(raw).hexdigest()=='8a414af89bfd50d5858c6eabb8811acaa808a3683a79cab71ed2a2d1528846e4'
ed=[]
def rep(x,y):
 global s
 assert s.count(x)==1,(s.count(x),x[:120])
 s=s.replace(x,y,1);ed.append((x,y))
def add(x,pre):rep(x,pre+x)
add('  K.meta=bodyMeta;', '''  if(K.name==='af37_buz_muhafizi'&&R.w?.length===1&&R.w[0].h==='L'&&R.w[0].p.at(-1)?.[0]===192&&
      !d.some((v,i)=>(i&3)===3&&v&&((i>>2)&511)>=256)){
    const sword=[],o=new Uint8ClampedArray(d);
    const band=[[54,143,153],[60,141,156],[70,145,160],[77,151,161],[84,157,164],[94,158,174],[100,159,185],
     [106,154,184],[115,154,187],[125,157,190],[135,163,193],[144,168,197],[154,174,201],
     [165,180,205],[175,184,208],[186,192,210],[196,202,210],[199,207,209]];
    for(let j=1;j<band.length;j++){
      const a=band[j-1],b=band[j];
      for(let x=a[0];x<(j===band.length-1?b[0]+1:b[0]);x++){
        const t=(x-a[0])/(b[0]-a[0]),lo=Math.round(a[1]+(b[1]-a[1])*t),hi=Math.round(a[2]+(b[2]-a[2])*t);
        for(let y=lo;y<=hi;y++){
          const p=(y*512+x)*4,r=o[p],g=o[p+1],bl=o[p+2];
          if(o[p+3]&&(x>=106||bl>r+20&&g>r+9&&g>35||x>=97&&y>=166&&bl>r+11))sword.push([x,y,p,lo,hi]);
        }
      }
    }
    if(sword.length>=1000&&sword.length<=3700){
      for(const [x,y,p,lo,hi] of sword){
        d.set(o.subarray(p,p+4),p+1024);d.fill(0,p,p+4);
        if(x>=100&&x<=170){
          const u=((lo-5)*512+x)*4,l=((hi+5)*512+x)*4,aa=o[u+3],bb=o[l+3],t=(y-lo+5)/(hi-lo+10);
          if((aa>155&&bb>155)||(x<132&&aa>180&&y<lo+(hi-lo)*.70)||(x>145&&bb>180&&y>lo+4)){
            const q=aa>150?u:l,r=bb>150?l:u;
            for(let c=0;c<3;c++)d[p+c]=Math.round((Math.min(o[q+c],c===0?116:129)*(1-t)+Math.min(o[r+c],c===0?116:129)*t)*.85);
            d[p+3]=Math.min(o[p+3],o[q+3],o[r+3]);
          }
        }
        aB[y*256+x]=d[p+3];
      }
      g.putImageData(new ImageData(d,512,256),0,0);K.img=cv;
      R=K.rig={...R,w:[{...R.w[0],box:[52,140,201,213]}]};K.m19Rigid=sword.length;
    }
  }
''')
add('function m01BladeAxis(R){','const M19_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
rep('||K.m18Rigid)K.restArm','||K.m18Rigid||K.m19Rigid)K.restArm')
rep('||P.m18Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose||P.m15Pose||P.m16Pose||P.m17Pose||P.m18Pose);',
    '||P.m18Pose||P.m19Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose||P.m15Pose||P.m16Pose||P.m17Pose||P.m18Pose||P.m19Pose);')
add("  const m10=K.name==='af37_kizil_duellocu'",'''  const m19=K.m19Rigid&&!env.dead&&!env.stun&&env.m19&&m01Sample(M19_KEYS[env.m19.k],env.m19.q,3);
  P.m19Pose=m19&&m19[8]>.001?m19:null;
  if(P.m19Pose){
    const w=m19[8],a=R.w[0].p.at(-1),ph=Math.atan2(a[1]-R.hL[1],(a[0]-R.hL[0])*R.f)/D2R+m19[7]-arm[W_]-elb[W_];
    dy=lerp(dy,m19[6]/Hs,w);lean=lerp(lean,m19[7],w);
    phiW=ph+wrap((m19[3]-ph)*D2R)/D2R*w;head=lerp(head,-m19[7]*.23,w);thr=0;
  }
''')
rep('  if(u.heroType===afM18Kind)env.m18=afM18Phase(u,env,P);','  if(u.heroType===afM18Kind)env.m18=afM18Phase(u,env,P);\n  if(u.heroType===afM19Kind)env.m19=afM19Phase(u,env,P);')
add('let afM01ArcBudget=0;', (H/'root.js').read_text()+'\n')
add("      if(f.k==='frost_ridge'&&f.card===afM18Kind&&afM18Ridge(f,p))continue;",
 "      if(f.k==='ice_spikes'&&f.card===afM19Kind&&afM19Lock(f,p))continue;\n")
rep("      af285Dmg(u,t,u.atk*.55,true,'#d6f3ff');af264Root(t,.9);",
    "      af285Dmg(u,t,u.atk*.55,true,'#d6f3ff');const rooted=af264Root(t,.9);")
rep("      af285Emit('ice_spikes',u,{x0:t.x,life:.95});",
    "      const f=af285Emit('ice_spikes',u,{x0:t.x,life:.95});\n      if(f&&rooted)afM19RootSource.set(f,{target:t});")
add('const AFP298_BODYFX = new WeakMap();','const afM19CoverOwners=new WeakMap();\n')
add("    if(e.at==='body')AFP298_BODYFX.set(u,f);","    if(f&&u.heroType===afM19Kind&&e.s===22)afM19CoverOwners.set(f,u);\n")
add('  if(afM10HitSeal(f,p))return;',"""  if(f.card===afM19Kind&&f.a===22&&(f.b|0)===0){
    const u=afM19CoverOwners.get(f);
    if(u&&(!(u.hp>0&&u.absorb>0&&u.absorbUntil>elapsed)||
      (u._af285Dome>0&&af285DomeImg(u._af285DomeC|0))))return;
  }
""")
rep("const labelX=f.card===afM18Kind?","const labelX=f.card===afM19Kind?afM17CaptionX(pos,half,f.team):f.card===afM18Kind?")
rep("function af327Text(u,txt,color){try{addCombatText(laneX(u.x),laneY(u.lane,laneX(u.x))-48,txt,color);}catch(e){}}",
    """function af327Text(u,txt,color){try{
      const x=laneX(u.x),y=laneY(u.lane,x);
      if(u.heroType==='af37_buz_muhafizi'&&txt==='EMİLDİ'&&u._af285Dome>0){
        const side=u.team==='ally'?-1:1;
        const safe=Math.max(26,Math.min(W-26,x+side*35));
        addCombatText(safe,y-36,txt,color);
      }else addCombatText(x,y-48,txt,color);
    }catch(e){}}""")
z=s
for x,y in reversed(ed):z=z.replace(y,x,1)
assert z.encode()==raw
b.write_text(s);print(hashlib.sha256(b.read_bytes()).hexdigest())
