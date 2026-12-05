from pathlib import Path
import hashlib,sys,json
a,b=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=a.read_bytes();s=raw.decode()
assert hashlib.sha256(raw).hexdigest()=='82c96d145087ac0b173919534922833533f32f9d96f6619ac6af79d20cbbb5fa'
ed=[]
def rep(x,y):
 global s
 assert s.count(x)==1,(s.count(x),x[:140])
 s=s.replace(x,y,1);ed.append((x,y))
def add(x,pre):rep(x,pre+x)
add('  K.meta=bodyMeta;', '''  if(K.name==='af37_altin_muhafiz'&&R.w?.length===1&&R.w[0].h==='L'&&R.w[0].p.at(-1)?.[0]===188&&
      !d.some((v,i)=>(i&3)===3&&v&&((i>>2)&511)>=256)){
    const sword=[],o=new Uint8ClampedArray(d);
    for(let x=106;x<=191;x++){
      const lo=Math.round(162+(x-106)*.53),hi=Math.round(183+(x-106)*.45);
      for(let y=lo;y<=hi;y++){
        const p=(y*512+x)*4,r=o[p],g=o[p+1],b=o[p+2];
        if(o[p+3]&&(x>158||b>=r-18&&g>=r-12&&g>59))sword.push([x,y,p,lo,hi]);
      }
    }
    if(sword.length>=480&&sword.length<=1550){
      for(const [x,y,p,lo,hi] of sword){
        d.set(o.subarray(p,p+4),p+1024);d.fill(0,p,p+4);
        if(x<153){
          const u=((lo-4)*512+x)*4,l=((hi+3)*512+x)*4;
          if(o[u+3]>175&&o[l+3]>175){
            const f=(y-lo+4)/(hi-lo+7);
            for(let c=0;c<3;c++)d[p+c]=Math.round((o[u+c]*(1-f)+o[l+c]*f)*.82);
            d[p+3]=Math.min(o[u+3],o[l+3],o[p+3]);
          }
        }
        aB[y*256+x]=d[p+3];
      }
      g.putImageData(new ImageData(d,512,256),0,0);K.img=cv;
      R=K.rig={...R,w:[{...R.w[0],box:[104,163,193,218]}]};K.m21Rigid=sword.length;
    }
  }
''')
add('function m01BladeAxis(R){','const M21_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
rep('||K.name==="af37_alev_muhafizi")K.restArm','||K.name==="af37_alev_muhafizi"||K.m21Rigid)K.restArm')
before='||P.m20Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose||P.m15Pose||P.m16Pose||P.m17Pose||P.m18Pose||P.m19Pose||P.m20Pose);'
rep(before,before.replace('||P.m20Pose)','||P.m20Pose||P.m21Pose)'))
add("  const m10=K.name==='af37_kizil_duellocu'",'''  const m21=K.m21Rigid&&!env.dead&&!env.stun&&env.m21&&m01Sample(M21_KEYS[env.m21.k],env.m21.q,3);
  P.m21Pose=m21&&m21[8]>.001?m21:null;
  if(P.m21Pose){
    const w=m21[8],a=R.w[0].p.at(-1),ph=Math.atan2(a[1]-R.hL[1],(a[0]-R.hL[0])*R.f)/D2R+m21[7]-arm[W_]-elb[W_];
    dy=lerp(dy,m21[6]/Hs,w);lean=lerp(lean,m21[7],w);
    phiW=ph+wrap((m21[3]-ph)*D2R)/D2R*w;head=lerp(head,-m21[7]*.19,w);thr=0;
  }
''')
rep('  if(u.heroType===afM20Kind)env.m20=afM20Phase(u,env,P);','  if(u.heroType===afM20Kind)env.m20=afM20Phase(u,env,P);\n  if(u.heroType===afM21Kind)env.m21=afM21Phase(u,env,P);')
add('let afM01ArcBudget=0;', (H/'gold.js').read_text()+'\n')
add("    if(P&&u.heroType===AF310_CLOUD)af310CloudCue(u,P);",
 "    if(P&&u.heroType===afM21Kind){afM21PalmCue(u,P);continue;}\n")

add("      if(f.card===afM20Kind&&f.k==='ember_nova'&&afM20Burst(f,p))continue;",
 "      if(f.card===afM21Kind&&f.k==='gold_burst'&&afM21Filament(f,p))continue;\n")
rep("const labelX=f.card===afM20Kind?","const labelX=f.card===afM21Kind?afM17CaptionX(pos,half,f.team):f.card===afM20Kind?")
rep('  const uncutH=top*1.39;',"""  const gift=afM21GoldStyle(u),uncutH=top*(gift?(gift.main?1.05:.86):1.39);""")
rep('  const Wf=Hf*2*.66;',"""  const Wf=Hf*2*(gift?.475:.66);""")
rep('  ctx.globalAlpha=u.hp>0?.72:.5; // birim kubbenin içinden görünür kalsın',
    '  ctx.globalAlpha=gift?(gift.main?.61:.47):u.hp>0?.72:.5; // retain native crack frames')
rep("t._af285Aegis=elapsed+4;af285DomeOn(t,'gold');",
    "t._af285Aegis=elapsed+4;af285DomeOn(t,'gold');afM21Tag(t,u,true);")
rep("a._af285Aegis=elapsed+4;af285DomeOn(a,'gold');n++;}",
    "a._af285Aegis=elapsed+4;af285DomeOn(a,'gold');afM21Tag(a,u,false);n++;}")
rep("    af285Emit('gold_burst',u,{x0:t.x,life:.7,a:n});",
    "    const f=af285Emit('gold_burst',u,{x0:t.x,life:.7,a:n});if(f)afM21Bursts.set(f,{u,t});")
add("    if(e.at==='body')AFP298_BODYFX.set(u,f);",
    "    if(f&&u.heroType===afM21Kind&&e.s===26&&c?.t&&afM21GoldStyle(c.t)?.source===u)afM21Sheet.set(f,c.t);\n")
add('  if(afM10HitSeal(f,p))return;',"""  if(f.card===afM21Kind&&f.a===26&&(f.b|0)===0){
    const u=afM21Sheet.get(f);
    if(u&&(!(u.hp>0&&u.absorb>0&&u.absorbUntil>elapsed)||
       (afM21GoldStyle(u)&&af285DomeImg(1))))return;
  }
""")
add("      if(u.heroType==='af37_buz_muhafizi'&&txt==='EMİLDİ'&&u._af285Dome>0){",
    """      const gift=txt==='EMİLDİ'&&afM21Gold?.get(u);
      if(gift&&gift.t0===u._af285Dome&&u._af285DomeC===1){
        const dir=Math.sign(u.x-gift.source.x)||(u.team==='ally'?1:-1);
        addCombatText(Math.max(25,Math.min(W-25,x+dir*42)),y-35,txt,color);return;
      }
""")
z=s
for x,y in reversed(ed):z=z.replace(y,x,1)
assert z.encode()==raw
b.write_text(s);print(hashlib.sha256(b.read_bytes()).hexdigest())
