const qaFinishTrace=[];
const qaOriginalGrant=grantProgression;
grantProgression=function(...args){const ret=qaOriginalGrant.apply(this,args);qaFinishTrace.push({decision:args[0],reward:{creditGain:ret.creditGain,gain:ret.gain,cupText:ret.cupText,saved:ret.saved}});return ret;};
window.qaLocalStone={
 begin(){
 const type='af37_tas_devi';profile.unlocked[type]=true;window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
 let seed=0x317;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
 try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
 if(!playing)throw Error('No match');
 const id=battleHandSlots.at(-1);battleCardMap[id].type=type;
 // Supply the test card and enough starting energy; all inputs and ticks after this are unmodified.
 energyCap=Math.max(energyCap,7);gold=7;renderBattleRoster();updateHUD();
 },
 read(){const s=units.find(u=>u.team==='ally'&&u.heroType==='af37_tas_devi');return {t:elapsed,playing,gold,duration:MATCH_DURATION,settlements:qaFinishTrace.slice(),result:$('endTitle')?.textContent,shown:!$('end')?.classList.contains('hide'),base:baseHP,enemyBase:[...enemyHP],deployed:matchStats.deployed,enemy:matchStats.enemyDeployed,damage:matchStats.damage,allyDamage:matchStats.allyDamageTaken,units:units.length,error:window.__afLastDrawError||null,stone:s?{x:s.x,lane:s.lane,hp:s.hp,facing:s.facingDir,walk:s._af321?.wW??null,rig:s._af321?.K?.name??null,hit:s._afHits||0,target:s._afTgt?.uid??null}:null};},
 target(lane=1){const rect=canvas.getBoundingClientRect(),x=W*.24,y=laneY(lane,x);return {x:rect.left+x*rect.width/W,y:rect.top+y*rect.height/H};}
};
