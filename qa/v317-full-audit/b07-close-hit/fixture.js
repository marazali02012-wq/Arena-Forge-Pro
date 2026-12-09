(()=>{
 let u,e,shotsFound=[],pending=null;const old=afBatchDraw2D, drawRig=AF321.draw2D;
 AF321.draw2D=function(ctx,k,...args){
  const report=pending; pending=null;
  const value=drawRig.call(this,ctx,k,...args);
  if(report&&k.name==='af37_cuce_savasci')report.rig=true;
  return value;
 };
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 afBatchDraw2D=function(a,k,s,v,...rest){
  const owns=a===u, eligible=owns&&Number.isFinite(s.tau)&&!v.stun&&
    ((s.tau<0&&a._af290WindEnd>v.t)||(s.tau>=0&&a._afHits>0&&v.t-a._afHitAt<.5))&&!af285PoseOf(a);
  const st=eligible?!!afBatchBitmapPool.peek(a.heroType):false;
  const ok=old.call(this,a,k,s,v,...rest);
  if(eligible){const row={time:elapsed,baked:ok,bitmap:st,tau:s.tau,weight:a._af321?.wA??0,rig:false};shotsFound.push(row);pending=ok?null:row;}
  return ok;
 };
 function unit(type,team,x,id){
  const s=heroStats(type);return {uid:id,team,lane:1,x,hp:10000,maxHp:10000,speed:0,mass:s.mass,power:s.power,atk:team===u?.team?80:50,
   cd:0,attackPeriod:s.period||.9,phase:0,heroType:type,level:s.level,isHero:false,isRoster:true,spawnedAt:elapsed,showLabelUntil:0,facingDir:team==='ally'?1:-1,dots:{},_af285R:Infinity};
 }
 window.__B07Close={
  start(){
   window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();
   return playing;
  },
  ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
  setup(team){
   stop();window.__AF321_FORCE_2D=true;af321Mode='2d';elapsed=10;last=performance.now();lastPresentedFrame=last;
   enemyClock=0;eventClock=0;enemyEnergy=0;enemyGoldClock=0;
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   afBatchBitmapPool.releaseReady();shotsFound=[];
   const dir=team==='ally'?1:-1;
   u=unit('af37_cuce_savasci',team,.5-dir*.017,701);u.atk=80;
   e=unit('af37_agir_zirhli',team==='ally'?'enemy':'ally',.5,702);e.atk=0;e.cd=9999;
   units=[u,e];
   return {pool:afBatchBitmapPool.stats(),hp:e.hp};
  },
  tick(){
   stop();enemyClock=0;eventClock=0;enemyEnergy=0;enemyGoldClock=0;
   tick(last+1000/60);stop();draw(0);
   return {e:elapsed,hp:e.hp,hits:u._afHits||0,hitAt:u._afHitAt??null,vis:!!u._vis,mode:af321Mode,err:window.__afLastDrawError||null,events:shotsFound.slice()};
  }
 };
})();
