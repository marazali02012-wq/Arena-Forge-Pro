from pathlib import Path
import hashlib,json,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode();edits=[]
assert hashlib.sha256(raw).hexdigest()=='70753fdd26646826001be63b905904cfcbf0400b3ad45ad71a08376a83174ba6'
keys=json.loads(Path(__file__).with_name('bow-keys.json').read_text())
assert keys['releaseFrame']==14 and len(keys['keys'])==15
def edit(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y,1);edits.append((x,y))
edit('if(R.quad||K.name==="af37_kilicli_asker"||K.name==="af37_agir_zirhli")K.restArm=', 'if(R.quad||K.name==="af37_kilicli_asker"||K.name==="af37_agir_zirhli"||K.name==="af37_orman_okcu")K.restArm=')
edit('function m01Keys(shot){','const M03_BOW_FBX='+json.dumps(keys['keys'],separators=(',',':'))+';\nfunction m01Keys(shot){')
edit('    if(P.m02Guard)m02Grip(K,P,out,i,P.m02Guard);\n    let th=P.wp[i];', '''    if(P.m02Guard)m02Grip(K,P,out,i,P.m02Guard);
    const m03=P.m03Grip;
    if(m03){
      const bow=R.wh===S, hand=R['h'+S], prior=apply(out,FA[i]*6,hand[0],hand[1]);
      const x=hand[0]+R.f*(bow?-12+12*m03[1]:44+58*(m03[3]-.42));
      const y=hand[1]-(bow?37*m03[2]:48*m03[4]);
      const w=m03[5],ik=armIK(K,out,i,[lerp(prior[0],x,w),lerp(prior[1],y,w)]);
      mulRot(out,UA[i]*6,out,CHEST*6,R['s'+S][0],R['s'+S][1],ik[0]);
      mulRot(out,FA[i]*6,out,UA[i]*6,R['e'+S][0],R['e'+S][1],ik[1]);
    }
    let th=P.wp[i];
    if(m03&&R.wh===S)th-=Math.atan2(out[FA[i]*6+1],out[FA[i]*6])*m03[5]*.82;''')
edit('  // M01 keeps its existing drawing and feet while both arms take the FBX grip.','''  // M03 only: FBX wrists, no root motion. Normal release stays on the real _afHitAt.
  const m03=K.name==='af37_orman_okcu'&&K.restArm&&!env.dead&&!env.stun&&env.m03Source
    ?m01Sample(M03_BOW_FBX,env.m03Source.phase??tau):null;
  P.m03Grip=m03&&m03[5]>.001?m03:null;
  if(P.m03Grip){phiW=NaN;thr=0;}
  // M01 keeps its existing drawing and feet while both arms take the FBX grip.''')
# Null normal timing must not coerce to zero and display a perpetual release pose.
edit('&&env.m03Source\n    ?m01Sample(M03_BOW_FBX,env.m03Source.phase??tau)', '&&env.m03Source&&(env.m03Source.phase??tau)!==null\n    ?m01Sample(M03_BOW_FBX,env.m03Source.phase??tau)')
edit('  const P=af285PoseOf(u),r=afM01HitVisual.get(u);', '''  const P=af285PoseOf(u),r=afM01HitVisual.get(u);
  if(u.heroType==='af37_orman_okcu'&&u.hp>0&&!u._afBattleGhost&&!env.stun){
    if(!P){
      const age=elapsed-(u._afHitAt??-999);
      if(age>=0&&age<.23)env.m03Source={phase:age/.23};
      else if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)
        env.m03Source={phase:-1+Math.max(0,Math.min(1,(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt)))};
    }
    else if(P.s===AF285_WIND)env.m03Source={phase:-1+P.p};
    else if(P.s===AF285_CAST)env.m03Source={phase:Math.min(.84,P.p*1.34)};
    else env.m03Source={phase:1};
  }''')
edit("function afM03FrostDraw(f,p){\n  if(f.card", "const af310M03BowArrows=new WeakMap();\nfunction afM03FrostDraw(f,p){\n  if(f.card")
edit("  const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1),dx=b.x-a.x,dy=b.y-a.y;","""  const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1);
  const shot=af310M03BowArrows.get(f);
  if(shot&&!shot.home){
    const u=shot.actor,k=u._af321;
    if(u.hp>0&&u.lane===f.lane&&k?.P?.m03Grip&&k.K&&k.V&&k.M){
      const m=AF321.muzzlePoint(k.K,k.M,k.V);
      if(m?.every(Number.isFinite)&&Math.hypot(m[0]-a.x,m[1]-(a.y-a.px*.55))<a.px*1.25)
        shot.home=[m[0],m[1]+a.px*.55];
    }
    shot.home||=[a.x,a.y];
  }
  if(shot?.home)[a.x,a.y]=shot.home;
  const dx=b.x-a.x,dy=b.y-a.y;""")
# Scope the shared scout event by the exact active definition.
old="""  onCast(u,c){af285Emit('scout_arrow',u,{x1:c.x,life:this.cast});},
  impact(u,c){
    const t=c.t;if(!af285ValidTarget(u,t,.31))return;"""
new="""  onCast(u,c){const fx=af285Emit('scout_arrow',u,{x1:c.x,life:this.cast});if(fx)af310M03BowArrows.set(fx,{actor:u,home:null});},
  impact(u,c){
    const t=c.t;if(!af285ValidTarget(u,t,.31))return;"""
edit(old,new)
v=s
for x,y in reversed(edits):v=v.replace(y,x,1)
assert v.encode()==raw
with q.open('xb') as f:f.write(s.encode())
print(hashlib.sha256(s.encode()).hexdigest())
