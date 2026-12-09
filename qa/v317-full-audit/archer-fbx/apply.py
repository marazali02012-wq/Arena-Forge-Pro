from pathlib import Path
import hashlib,json,sys
D=Path(__file__).parent
s=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest()=='94775b0a6c0761c29b3c69c92c6bd3624984ae724abac1a9c48945320ab9302f'
s=s.decode()
keys=json.loads((D/'bow-keys.json').read_text())
assert keys['sourceSHA256']=='b02f8ddb094da36c458b23cba89ab9c4ee796153c1e8bf2eb89ade22333a3184' and keys['releaseFrame']==14 and len(keys['keys'])==15
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:110])
 s=s.replace(a,b,1)
a='  if(R.quad)K.restArm='
e(a,'  if(R.quad||K.name==="af37_orman_okcu")K.restArm=')
a='function solve(K,P,out){'
e(a,(D/'motion.js').read_text().replace('__EXACT_KEYS__',json.dumps(keys['keys'],separators=(',',':')))+a)
a='    let th=P.wp[i];'
e(a,'''    const m03=P.m03Grip;
    if(m03){
      const bow=R.wh===S, hand=R['h'+S], prior=apply(out,FA[i]*6,hand[0],hand[1]);
      const x=hand[0]+R.f*(bow?-12+12*m03[1]:44+58*(m03[3]-.42));
      const y=hand[1]-(bow?37*m03[2]:59*m03[4]);
      const w=m03[5],ik=armIK(K,out,i,[lerp(prior[0],x,w),lerp(prior[1],y,w)]);
      mulRot(out,UA[i]*6,out,CHEST*6,R['s'+S][0],R['s'+S][1],ik[0]);
      mulRot(out,FA[i]*6,out,UA[i]*6,R['e'+S][0],R['e'+S][1],ik[1]);
    }
'''+a+'''
    if(m03&&R.wh===S)th-=Math.atan2(out[FA[i]*6+1],out[FA[i]*6])*m03[5]*.82;''')
a='  if(!isNaN(phiW))P.phi[W_]=phiW;'
e(a,'''  const m03=K.name==='af37_orman_okcu'&&K.restArm&&!env.dead&&!env.stun&&Number.isFinite(env.m03Phase)?af317BowSample(env.m03Phase):null;
  P.m03Grip=m03&&m03[5]>.001?m03:null;
  if(P.m03Grip){phiW=NaN;thr=0;}
'''+a)
a='return {RIGS,STYLE,register,get,kinds,newState,pose,view,bonePoint,apply,begin,push,flush,draw2D,'
e(a,a+'bowCanvas:af317BowCanvas,')
a='  af285PoseEnv(u,env);const M=AF321.pose(poseK,st,env);'
e(a,'''  if(u.heroType==='af37_orman_okcu'&&!u._afBattleGhost&&!stun&&u.hp>0&&!af285PoseOf(u)){
    const age=elapsed-(u._afHitAt??-999);
    if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)
      env.m03Phase=-1+Math.max(0,Math.min(1,(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt)));
    else if(age>=0&&age<.23)env.m03Phase=age/.23;
  }
'''+a)
a='  else if(!afM01DrawBakedAttack(u,K,st,env,V,x,y,afGhostAlpha,outline)'
e(a,'''  else if(st.P.m03Grip){
    const af317DrawBowCanvas=AF321.bowCanvas;
    if(!af317DrawBowCanvas(ctx,K,M,V,afGhostAlpha,flash,outline,LOW_POWER_DEVICE))AF321.draw2D(ctx,K,M,V,afGhostAlpha,flash,outline,LOW_POWER_DEVICE);
  }
'''+a)
res=s.encode()
Path(sys.argv[2]).write_bytes(res)
print(hashlib.sha256(res).hexdigest())
