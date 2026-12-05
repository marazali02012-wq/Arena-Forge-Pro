from pathlib import Path
import hashlib,json,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode();edits=[]
assert hashlib.sha256(raw).hexdigest()=='ed9f159ffecb3213dfe67a501f0a0e13db77ad91a633194865641c2ac6f418ff'
data=json.loads(Path(__file__).with_name('keys.json').read_text())
assert [data[k]['contact'] for k in ('normal','special')]==[15,27]
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);edits.append((a,b))
edit("function m01BladeAxis(R){","const M09_KEYS="+json.dumps({k:v['keys'] for k,v in data.items()},separators=(',',':'))+""";
function m09Hands(K,M,i,pos){
 const R=K.rig,S=i?'R':'L',h=R['h'+S],p=apply(M,FA[i]*6,h[0],h[1]),k=i?4:1,w=pos[8];
 const t=[lerp(p[0],pos[k],w),lerp(p[1],pos[k+1],w)],ik=armIK(K,M,i,t);
 mulRot(M,UA[i]*6,M,CHEST*6,R['s'+S][0],R['s'+S][1],ik[0]);
 mulRot(M,FA[i]*6,M,UA[i]*6,R['e'+S][0],R['e'+S][1],ik[1]);
}
function m01BladeAxis(R){""")
edit('||K.name==="af37_orman_okcu")K.restArm','||K.name==="af37_orman_okcu"||K.name==="af37_cuce_savasci")K.restArm')
edit("const ax=P.m01Grip&&i===0?m01BladeAxis(R):K.itemAxis[i];","const ax=i===0&&P.m09Pose&&R.w?.[0]?.c?[R.w[0].c[0]-R.hL[0],R.w[0].c[1]-R.hL[1]]:P.m01Grip&&i===0?m01BladeAxis(R):K.itemAxis[i];")
edit("    if(P.m01Grip)m01Grip(K,P,out,i,P.m01Grip);","    if(P.m01Grip)m01Grip(K,P,out,i,P.m01Grip);\n    if(P.m09Pose)m09Hands(K,out,i,P.m09Pose);")
edit("  const m01=K.name==='af37_kilicli_asker'","""  const m09=K.name==='af37_cuce_savasci'&&K.restArm&&!env.dead&&!env.stun&&env.m09&&
    m01Sample(M09_KEYS[env.m09.kind],env.m09.t,3);
  P.m09Pose=m09&&m09[8]>.001?m09:null;
  if(P.m09Pose){
    const w=m09[8],a=R.w[0].c,ph=Math.atan2(a[1]-R.hL[1],(a[0]-R.hL[0])*R.f)/D2R+lean-arm[W_]-elb[W_];
    dy=lerp(dy,m09[6]/Hs,w);lean=lerp(lean,m09[7],w);
    phiW=ph+wrap((m09[3]-ph)*D2R)/D2R*w;thr=0;
  }
  const m01=K.name==='af37_kilicli_asker'""")
edit('const afM08ContactTime=new WeakMap();','const afM08ContactTime=new WeakMap();\nconst afM09ContactTime=new WeakMap();')
edit("""  const P=af285PoseOf(u),r=afM01HitVisual.get(u);
  if(u.heroType==='af37_orman_okcu'""","""  const P=af285PoseOf(u),r=afM01HitVisual.get(u);
  if(u.heroType==='af37_cuce_savasci'&&u.hp>0&&!env.stun&&!u._afBattleGhost){
    if(P?.s===AF285_WIND)env.m09={kind:'special',t:-1+P.p*.8};
    else if(P?.s===AF285_CAST)env.m09={kind:'special',t:-.2+P.p*.2};
    else if(P?.s===AF285_REC&&Math.abs((afM09ContactTime.get(u)??-9)-u._af285A)<.08)
      env.m09={kind:'special',t:P.p};
    else if(!P){
      const age=elapsed-(u._afHitAt??-9);
      if(age>=0&&age<.36)env.m09={kind:'normal',t:age/.36};
      else if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)
        env.m09={kind:'normal',t:Math.min(-.003,-1+(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt))};
    }
  }
  if(u.heroType==='af37_orman_okcu'""")
edit("    af285Dmg(u,t,u.atk*.7,true,'#ffd9a0');","    af285Dmg(u,t,u.atk*.7,true,'#ffd9a0');\n    afM09ContactTime.set(u,elapsed);")
edit("  if(st.tau!==null&&st.tau>-.24&&st.tau<.32&&(AF321.STYLE[rig.atk]||{}).trail){","  if(st.P.m09Pose)st.trail.length=0;\n  if(!st.P.m09Pose&&st.tau!==null&&st.tau>-.24&&st.tau<.32&&(AF321.STYLE[rig.atk]||{}).trail){")
edit(" function paint(ctx,img,fw,fh,frame,x,y,width,height,anchorX,anchorY,flip,blend,alpha){",Path(__file__).with_name('volume.js').read_text()+"\n function paint(ctx,img,fw,fh,frame,x,y,width,height,anchorX,anchorY,flip,blend,alpha){")
edit("   let m01Meshes=0;","   let m01Meshes=0,m09Meshes=0;")
edit("{minor:true,flip,alpha:.99,anchorX:.44,anchorY:.48});","{minor:true,flip,alpha:.99,anchorX:.44,anchorY:.48,hammerOwner:u,hammerLane:u.lane});")
edit("     paint(ctx,s.img,s.fw,s.fh,frame,x,y,e.size,e.height||e.size,e.anchorX,anchor,e.flip,s.blend,e.alpha);","""
     if(e.key==='m09_hammer_contact'&&e.hammerOwner&&m09Meshes<3){
       if(!e.hammerOrigin){
         const st=e.hammerOwner._af321;
         if(st?.P?.m09Pose&&e.hammerOwner.lane===e.hammerLane&&st.K&&st.M&&st.V){
           const h=st.K.rig.w[0].c,t=AF321.bonePoint(st.K,st.M,AF321.BONES.WP[0],h[0],h[1],st.V);
           if(t?.every(Number.isFinite)&&Math.hypot(t[0]-x,t[1]-y)<e.size*.6)e.hammerOrigin=[x+(t[0]-x)*.48,y+(t[1]-y)*.48];
         }
         if(!e.hammerOrigin)e.hammerOrigin=[x,y];
       }
       if(afM09DrawLive(e,age,e.hammerOrigin[0],e.hammerOrigin[1])){m09Meshes++;return true;}
     }
     paint(ctx,s.img,s.fw,s.fh,frame,x,y,e.size,e.height||e.size,e.anchorX,anchor,e.flip,s.blend,e.alpha);""")
z=s
for a,b in reversed(edits):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
