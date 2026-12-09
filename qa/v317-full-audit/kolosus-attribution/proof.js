// Uses applied damage events (direct, projectile and secondary), not nominal attack power.
const qaAttribution=createBossAttribution();
const qaOriginalCombatEvent=af264CombatEvent;
af264CombatEvent=function(event,unit,source,amount){
 if(event==='damaged'&&qaNeutralBoss&&unit===qaNeutralBoss)qaAttribution.record(qaOwner.get(source),amount);
 return qaOriginalCombatEvent.apply(this,arguments);
};
