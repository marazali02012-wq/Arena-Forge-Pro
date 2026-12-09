
window.qaBodyPreview=(()=>{
 let tracked=[], savedFlush=null, calls=0, renderOrder=[];
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let subject=null,enemy=null;
 const longProbe=false;
 function make(type,team,lane,x,uid){const s=heroStats(type);return {uid,team,lane,x,hp:10000,maxHp:10000,
 speed:0,mass:s.mass,power:s.power,atk:0,cd:100000,attackPeriod:s.period||1,phase:0,heroType:type,level:s.level,isHero:false,
 isRoster:true,spawnedAt:elapsed,showLabelUntil:0,facingDir:team==='ally'?1:-1,dots:{},_af285R:Infinity};}
 return {begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
 try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();if(!playing)throw Error('No engine');},
 ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
 testSetup(mode, test){
  stop();
  elapsed=10;last=performance.now();lastPresentedFrame=last;
  enemyClock=0;eventClock=0;af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];combatTexts=[];
  window.__AF321_FORCE_2D=mode==='2d';
  if(mode==='gl'&&!AF321.hasGL())throw Error('no GL');
  af321Mode=mode;
  const stone=make('af37_tas_devi',W===740?'ally':'enemy',test==='front'?0:1,.5,21101);
  const small=make('afn_zincir_kiran',W===740?'enemy':'ally',test==='front'?1:0,.5,21102);
  units=[stone,small];tracked=[stone,small];
  if(!savedFlush){
  savedFlush=AF321.flush;AF321.flush=function(...args){calls++;renderOrder.push('webgl');return savedFlush.apply(this,args);};
  const old=afpDrawAtlasUnit;afpDrawAtlasUnit=function(u,...args){const ok=old(u,...args);if(ok&&u.uid===21102)renderOrder.push('canvas');return ok;};
 }
  for(const u of tracked){u._af285R=Infinity;u.attackPulse=0;}
  return true;
 },
 testFrame(delta,hit,step){
  if(Number.isFinite(step)){tracked[1].x=.64-step*.02;tracked[1].animMove=.78;}
  elapsed+=delta;
  if(hit){for(const u of tracked){u.hp-=45;u.hitFlash=.18;}}
  calls=0;renderOrder=[];draw(0);
  return {lit:typeof af317RearAtlasLight==='function'&&af317RearAtlasLight(tracked[1],tracked[1]._vis.x,tracked[1]._vis.y,tracked[1]._vis.px),calls,renderOrder:renderOrder.slice(),mode:af321Mode,err:window.__afLastDrawError||null,positions:tracked.map(u=>({hp:u.hp,x:u.x,lane:u.lane,kind:u._af321?.K?.name||null,custom:window.AFNewMinions.has(u.heroType),hurt:u._af321?.hurt||0,flash:u.hitFlash||0,vis:u._vis?{x:u._vis.x,y:u._vis.y,px:u._vis.px,top:u._vis.top}:null}))};
 },
 stop(){stop();playing=false;}
 };
})();
