// Preserve native damage options; this context is only read by the audit observer.
const qaStatusOwners=createStatusOwners(),qaUnowned=[],qaSourceBurn=[],qaBossHeals=[];
let qaDotOwner=null;
function qaApplyRuul(target,dps,dur,kind,u){
 const previous=target.dots?.[kind];
 af327AddDot(target,dps,dur,kind,u.team);
 if(target===qaNeutralBoss)qaStatusOwners.remember(previous,target.dots?.[kind],qaOwner.get(u));
}
function qaDealStatus(target,status,amount,options){
 const previous=qaDotOwner;
 qaDotOwner=target===qaNeutralBoss?qaStatusOwners.read(status):null;
 try{return af327DealDamage(target,amount,options);}finally{qaDotOwner=previous;}
}
function qaWatchBossHp(boss){
 let hp=boss.hp;
 Object.defineProperty(boss,'hp',{enumerable:true,configurable:true,get(){return hp;},set(value){
  if(Number.isFinite(value)&&value>hp)qaBossHeals.push({before:hp,after:value,amount:value-hp,t:elapsed});
  hp=value;
 }});
}
const qaAttribution=createBossAttribution();
const qaObservedEvent=af264CombatEvent;
af264CombatEvent=function(event,unit,source,amount,kind){
 if(event==='damaged'&&unit===qaNeutralBoss&&amount>0){
  const owner=qaOwner.get(source)??(kind==='dot'?qaDotOwner:null);
  qaAttribution.record(owner,amount);
  if(!owner)qaUnowned.push({t:elapsed,hp:unit.hp,amount,kind});
  else if(kind==='dot'&&qaDotOwner)qaSourceBurn.push({...owner,t:elapsed,hp:unit.hp,amount});
 }
 return qaObservedEvent.apply(this,arguments);
};
