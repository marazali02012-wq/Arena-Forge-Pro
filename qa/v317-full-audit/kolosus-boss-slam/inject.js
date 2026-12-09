const qaOwner=new WeakMap(),qaHits=[];
let qaPlayed=0,qaNeutralBoss=null;const qaBossHits=[];
const qaApplyHit=af323ApplyHit;
af323ApplyHit=function(u,v){
 const before=v?.hp, a=qaOwner.get(u),b=qaOwner.get(v);
 const ret=qaApplyHit.apply(this,arguments);
 if(a&&v===qaNeutralBoss&&before>v.hp&&qaBossHits.length<150)qaBossHits.push({team:a.team,seat:a.seat,before,hp:v.hp,loss:before-v.hp});
 if(a&&b&&before>v.hp&&qaHits.length<150)qaHits.push({from:a.seat,to:b.seat,fromTeam:a.team,toTeam:b.team,lane:u.lane,damage:before-v.hp});
 return ret;
};
const qaOldAiTick=af329Tick;
af329Tick=function(dt){if(!window.h10OwnQA)return qaOldAiTick(dt);};
function qaEnemyCard(cmd,hand){
 const oldAi=af329,oldEnergy=enemyEnergy,oldPve=window.__AF36PveAI;
 const publicSeat={hand:hand.map(id=>battleCardMap[id]).filter(Boolean),discard:[],drawAt:[],cd:{},last:[],plays:0,rejected:0,lv:heroLevel(battleCardMap[cmd.cardId]?.type)||1,pve:true};
 try{
  af329=publicSeat;enemyEnergy=gold;window.__AF36PveAI=()=>true;
  const result=AFP_LocalMatchAdapter.send(cmd);
  if(result.ok){
   const cost=gold-enemyEnergy;gold=enemyEnergy;
   cycleBattleCard(cmd.cardId);
   return {...result,cost};
  }
  return result;
 }finally{af329=oldAi;enemyEnergy=oldEnergy;window.__AF36PveAI=oldPve;}
}
const qaSlamHits=[];
const qaDamageOriginal=af327DealDamage;
af327DealDamage=function(target,amount,options){
 const before=target?.hp,member=qaOwner.get(target);
 const got=qaDamageOriginal.apply(this,arguments);
 if(qaNeutralBoss&&member&&options?.kind==='boss_slam'&&before>target.hp&&qaSlamHits.length<120){
   qaSlamHits.push({t:elapsed,team:member.team,seat:member.seat,lane:target.lane,before,after:target.hp,damage:before-target.hp,visibleAttack:qaNeutralBoss.attackPulse>0});
 }
 return got;
};
