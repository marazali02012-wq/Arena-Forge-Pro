from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='0b60e2b63dbcc4a20df49a461c2c8c3936ce7c026856249c8e6d0aae94b68adf'
def rep(a,b):
 global src
 a,b=a.encode(),b.encode()
 assert src.count(a)==1,(src.count(a),a)
 src=src.replace(a,b)
rep('function draw2D(ctx,K,M,V,alpha,flash,outline){','''const afHeroicStrideRigs=new Set(['af37_kilicli_asker','af37_cuce_savasci','af37_orman_okcu']);
function draw2D(ctx,K,M,V,alpha,flash,outline,stride=0){''')
rep('''  const t=T(CHEST);const tr=ctx.getTransform();
  ctx.transform(t[0],t[1],t[2],t[3],t[4],t[5]);
  ctx.drawImage(K.img,0,0,256,256,0,0,256,256);
  ctx.setTransform(tr);''','''  const t=T(CHEST);const tr=ctx.getTransform();
  const stepped=stride>.02&&afHeroicStrideRigs.has(K.name)&&R.fL&&R.fR;
  const cut=stepped?Math.round(Math.min(R.kL[1],R.kR[1])-7):256;
  ctx.transform(t[0],t[1],t[2],t[3],t[4],t[5]);
  ctx.drawImage(K.img,0,0,256,cut,0,0,256,cut);
  ctx.setTransform(tr);
  if(stepped){
    // Existing art and foot solver, two bounded lower-leg draws; top of each strip stays attached.
    const split=Math.round((R.fL[0]+R.fR[0])*.5);
    const pts=[R.fL,R.fR];
    for(let i=0;i<2;i++){
      const foot=pts[i],left=foot[0]<pts[1-i][0],l=left?0:split,w=left?split:256-split;
      const sh=T(SH[i]),ext=Math.max(10,foot[1]-cut);
      const project=(m,j)=>m[j]*foot[0]+m[j+2]*foot[1]+m[j+4];
      const dx=Math.max(-9,Math.min(9,project(sh,0)-project(t,0)))*stride/ext;
      const dy=Math.max(-6,Math.min(6,project(sh,1)-project(t,1)))*stride/ext;
      ctx.transform(t[0],t[1],t[2]+dx,t[3]+dy,t[4]-dx*cut,t[5]-dy*cut);
      ctx.drawImage(K.img,l,cut-1,w,257-cut,l,cut-1,w,257-cut);
      ctx.setTransform(tr);
    }
  }''')
rep('else AF321.draw2D(ctx,K,M,V,afGhostAlpha,flash,outline);',
    '''else AF321.draw2D(ctx,K,M,V,afGhostAlpha,flash,outline,(!u._afBattleGhost&&!eng&&!stun)?Math.min(1,(u.animMove||0)*1.4)*st.wW:0);''')
rep('''function af310MeleeClearance(a,b,ac=af290Unit(a)){
  if(ac?.delivery!=='melee'||a.team===b.team||a.lane!==b.lane)return 0;
  const bc=af290Unit(b);
  return bc?.delivery==='melee'?Math.min(.054,Math.min(ac.range,bc.range)*.88):0;
}''','''function afHeroicSpecialClearance(u){
  return u.isBoss||u.isCommander||u.isBarrier||u.isSummon||u._afSkeletonPack||u.heroType?.includes('alize')||u._afp177CaptiveBy;
}
function afHeroicOrdinaryMelee(u,c){
  return c?c.delivery==='melee':u.enemyType==='raider'||u.enemyType==='grunt'||u.enemyType==='brute'||af34033IsCloseCombat(u);
}
function af310MeleeClearance(a,b,ac=af290Unit(a)){
  if(!a||!b||a.team===b.team||a.lane!==b.lane)return 0;
  const bc=af290Unit(b);
  const old=ac?.delivery==='melee'&&bc?.delivery==='melee'?Math.min(.054,Math.min(ac.range,bc.range)*.88):0;
  // First rollout only in 1v1 lane modes; special teleport, bosses, carries and barriers keep their old rules.
  if((gameMode!=='arena'&&gameMode!=='duel')||afHeroicSpecialClearance(a)||afHeroicSpecialClearance(b))return old;
  if(afHeroicOrdinaryMelee(a,ac)&&afHeroicOrdinaryMelee(b,bc)){
    return Math.max(old,Math.min(.070,Math.min(unitAttackRange(a),unitAttackRange(b))*.985));
  }
  return old;
}''')
rep('''      if(ahead>=0&&ahead<=Math.abs(next-u.x)+.054&&!af264Hidden(other)){
        const gap=af310MeleeClearance(u,other,moverCard);
        if(gap)next=dir>0?Math.min(next,other.x-gap):Math.max(next,other.x+gap);
      }''','''      if(ahead>=0&&ahead<=Math.abs(next-u.x)+.070&&!af264Hidden(other)){
        const gap=af310MeleeClearance(u,other,moverCard);
        if(gap)next=dir>0?Math.min(next,other.x-gap):Math.max(next,other.x+gap);
      }''')
rep("lunge=Math.max(0,Math.min(px*.5,Math.abs(laneX(liveTgt.x)-x)-half-reach));", """const cap=af310MeleeClearance(u,liveTgt)>.054?px*.22:px*.5;
    lunge=Math.max(0,Math.min(cap,Math.abs(laneX(liveTgt.x)-x)-half-reach));""")
rep("function af320DrawHeroLegacy(u){", """const afHeroicStandOff=new WeakMap();
function afHeroicVisualDX(u,px){
  if(!playing||u._afBattleGhost)return 0;
  const prev=afHeroicStandOff.get(u),target=u._afTgt;
  let wanted=0;
  if(u._afEng===1&&target&&target.hp>0&&af310MeleeClearance(u,target)>.054){
    const x=laneX(u.x),tx=laneX(target.x);
    const gap=Math.abs(tx-x);
    if(gap>0)wanted=Math.sign(x-tx)*Math.min(px*.11,Math.max(0,px*1.15-gap)*.48);
  }
  if(!prev&&!wanted)return 0;
  const dt=prev?Math.max(0,Math.min(.12,elapsed-prev.t)):.05;
  const dx=(prev?.dx||0)+(wanted-(prev?.dx||0))*Math.min(1,dt*15);
  if(Math.abs(dx)<.04&&!wanted){afHeroicStandOff.delete(u);return 0;}
  afHeroicStandOff.set(u,{t:elapsed,dx});
  return dx;
}
function af320DrawHeroLegacy(u){""")
rep("x=laneX(u.x)+af310ArcherVisualDX(u,px),y=", "x=laneX(u.x)+af310ArcherVisualDX(u,px)+afHeroicVisualDX(u,px),y=")
rep("x=laneX(u.x)+af285PoseDX(u,px)+af310ArcherVisualDX(u,px),k2=", "x=laneX(u.x)+af285PoseDX(u,px)+af310ArcherVisualDX(u,px)+afHeroicVisualDX(u,px),k2=")
rep("x:u.x,_af310VisualDX:af310ArcherVisualState.get(u)?.dx||0,","x:u.x,_af310VisualDX:(af310ArcherVisualState.get(u)?.dx||0)+(afHeroicStandOff.get(u)?.dx||0)/Math.max(1,laneX(1)-laneX(0)),")
Path(sys.argv[2]).write_bytes(src)
