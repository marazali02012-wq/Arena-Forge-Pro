const afA15Sprite=new Image();afA15Sprite.decoding='async';afA15Sprite.src=__ATLAS__;
const afA15Bounds=__BOXES__,afA15State=new WeakMap();
function afA15Draw(u,R,C,x,y,px,k2){
 if(!afA15Sprite.complete||!afA15Sprite.naturalWidth||u.hp<=0||u._afBattleGhost||u._af205Boss||u.isBoss||af321Mode==='legacy')return false;
 const K=af321Ready(R.kind);if(!K)return false;
 if(af321Mode==='gl'&&AF321.queueLength())af316FlushLaneDepth();
 let st=afA15State.get(u);if(!st){st={x:u.x,lane:u.lane,hp:u.hp,gait:0,hurt:-Infinity};afA15State.set(u,st);}
 const live=u._afTgt&&u._afTgt.hp>0&&units.includes(u._afTgt),facing=live&&!u._afTower&&(u.facingDir===1||u.facingDir===-1)?u.facingDir:u.team==='ally'?1:-1;
 const d=(u.x-st.x)*facing,moving=st.lane===u.lane&&d>.00001&&d<.13;
 if(moving)st.gait=(st.gait+d/.085)%1;
 if(u.hp<st.hp)st.hurt=elapsed;st.hp=u.hp;st.x=u.x;st.lane=u.lane;
 const p=af285PoseOf(u),age=elapsed-(u._afA15ContactAt??-Infinity),rec=Math.min(.36,(u.attackPeriod||1.2)*.4),hurt=elapsed-st.hurt;
 const wind=u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt&&(u.stunUntil||0)<=elapsed;
 let key='idle',frame=[0,1,2,3][Math.floor(Math.max(0,elapsed+(u.phase||0)*.21)*4)%4];
 if(p){key='special';const done=!!u._af285C?.done;frame=p.s===AF285_WIND?(p.p<.42?12:13):p.s===AF285_CAST?(done?14:13):done?(p.p<.42?14:15):15;}
 else if(age>=0&&age<rec){key='normal';frame=age<rec*.42?10:11;}
 else if(wind){key='normal';frame=(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt)<.35?8:9;}
 else if(hurt>=0&&hurt<.36){key='hurt';frame=16+Math.min(7,Math.floor(hurt/.045));}
 else if(moving&&(u.stunUntil||0)<=elapsed){key='walk';frame=4+Math.min(3,Math.floor(st.gait*4));}
 const box=afA15Bounds[frame],top=(K.meta.base+1-K.meta.b.y)*af321Scale(K,px),scale=top/(340-afA15Bounds[0][1]);
 ctx.save();ctx.translate(x,y);ctx.scale(facing,1);ctx.globalAlpha*=u.isEcho?.67:1;
 ctx.drawImage(afA15Sprite,frame%4*384,Math.floor(frame/4)*384,384,384,-190*scale,-340*scale,384*scale,384*scale);ctx.restore();
 u._vis={x,y,top:(340-box[1])*scale,px,cls:R.cls,C,k2,blue:R.blue,muzzleX:x+facing*(box[2]-190)*scale,muzzleY:y-top*.55};
 if(u._afHealAt&&u._afHealAt!==u._afAtlasHealSeen){u._afAtlasHealSeen=u._afHealAt;af321Heals.push({u,by:u._afHealBy||null,t0:elapsed,shaman:false});}
 window.__A15Audit?.set(u,{key,frame,facing,contact:u._afA15ContactAt??null,phase:p?.s||0,impact:!!u._af285C?.done});return true;
}
