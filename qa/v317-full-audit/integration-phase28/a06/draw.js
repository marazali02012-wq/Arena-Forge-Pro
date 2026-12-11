const afA06Sprite=new Image();afA06Sprite.decoding='async';afA06Sprite.src=__ATLAS__;
const afA06Bounds=__BOUNDS__,afA06State=new WeakMap();
function afA06Draw(u,R,C,x,y,px,k2){
 if(!afA06Sprite.complete||!afA06Sprite.naturalWidth||u.hp<=0||u._afBattleGhost||u._af205Boss)return false;
 const K=af321Ready(R.kind);if(!K)return false;
 if(af321Mode==='gl'&&AF321.queueLength())af316FlushLaneDepth();
 let st=afA06State.get(u);if(!st){st={x:u.x,lane:u.lane,hp:u.hp,gait:0,hurt:-Infinity};afA06State.set(u,st);}
 const facing=u.facingDir===1||u.facingDir===-1?u.facingDir:u.team==='ally'?1:-1;
 const d=(u.x-st.x)*facing,moving=st.lane===u.lane&&d>.00001&&d<.13;
 if(moving)st.gait=(st.gait+d/.065)%1;
 if(u.hp<st.hp)st.hurt=elapsed;st.hp=u.hp;st.x=u.x;st.lane=u.lane;
 const p=af285PoseOf(u),age=elapsed-(u._afA06ContactAt??-Infinity),rec=Math.min(.33,(u.attackPeriod||.9)*.4);
 const wind=u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt&&(u.stunUntil||0)<=elapsed;
 let key='idle',frame=Math.floor(Math.max(0,elapsed+(u.phase||0)*.21)*6)%4;
 if(p){key='special';frame=p.s===1?(p.p<.5?12:13):p.s===2?(u._af285C?.done?14:13):(p.p<.4?14:15);}
 else if(age>=0&&age<rec){key='normal';frame=age<rec*.4?10:11;}
 else if(wind){key='normal';frame=(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt)<.35?8:9;}
 else if(elapsed-st.hurt<.24){key='hurt';frame=16+Math.min(3,Math.floor((elapsed-st.hurt)/.06));}
 else if(moving){key='walk';frame=4+Math.min(3,Math.floor(st.gait*4));}
 const box=afA06Bounds[frame],top=(K.meta.base+1-K.meta.b.y)*af321Scale(K,px),scale=top/264;
 ctx.save();ctx.translate(x,y);ctx.scale(facing,1);ctx.globalAlpha*=u.isEcho?.67:1;
 ctx.drawImage(afA06Sprite,frame%4*352,Math.floor(frame/4)*352,352,352,-176*scale,-310*scale,352*scale,352*scale);ctx.restore();
 u._vis={x,y,top:(310-box[1])*scale,px,cls:R.cls,C,k2,blue:R.blue,muzzleX:x+facing*(box[2]-176)*scale,muzzleY:y-top*.55};
 if(u._afHealAt&&u._afHealAt!==u._afAtlasHealSeen){u._afAtlasHealSeen=u._afHealAt;af321Heals.push({u,by:u._afHealBy||null,t0:elapsed,shaman:false});}
 window.__A06Audit?.set(u,{key,frame,facing,contact:u._afA06ContactAt??null,phase:p?.s||0,done:!!u._af285C?.done});return true;
}
