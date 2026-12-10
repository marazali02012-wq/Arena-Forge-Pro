window.qaBowSpecial=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let me,target,drawn=[],frame=0;
 function make(type,team,lane,x,uid){
  const st=heroStats(type);
  return {uid,heroType:type,team,lane,x,level:st.level,hp:3000,maxHp:3000,atk:st.atk,cd:99,attackPeriod:st.period,isRoster:true,speed:0,power:st.power,mass:st.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:team==='ally'?1:-1,_af285R:9999};
 }
 const drawSheet=AF285_VFX.sheetfx;
 AF285_VFX.sheetfx=function(f,p){
  if(!me||f.card!==me.heroType||f.a!==7)return drawSheet(f,p);
  const old=ctx.drawImage, pos=af285Pos(target);
  ctx.drawImage=function(im,sx,sy,cw,ch,dx,dy,w,h){
    drawn.push({p,dx,dy,w,h,foot:pos.y,px:pos.px,top:pos.top});
    return old.apply(this,arguments);
  };
  try{return drawSheet(f,p);}finally{ctx.drawImage=old;}
 };
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();
   window.__AF321_FORCE_2D=true;af321Mode='2d';},
  ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
  setup(id,team,lane,variant){
   stop();elapsed=10;last=performance.now();lastPresentedFrame=last;
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   af330State=0x316;let seed=813;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   const dir=team==='ally'?1:-1,opp=team==='ally'?'enemy':'ally', gap=id==='af37_orman_okcu'?.12:id==='af37_agir_zirhli'||id==='af37_cuce_savasci'||id==='af37_dovus_ustasi_ii'||id==='af37_kizil_duellocu'?.055:variant==='normal'?.06:.14;
   me=make(id,team,lane,.5-dir*gap/2,701);target=make('af37_kilicli_asker',opp,lane,.5+dir*gap/2,702);
   if(variant==='normal')me.cd=.2;else me._af285R=10.20;
   units=[me,target];frame=0;draw(0);stop();
  },
  step(mode){
   stop();if(mode==='cut'&&me._af285S===AF285_WIND&&elapsed>=10.30)me.stunUntil=elapsed+.9;
   if(mode==='afterFirst'&&target.hp<3000)me.stunUntil=elapsed+.5;
   if(mode==='stealth')me._af264Stealth=elapsed+.08;
   drawn=[];me.__qaBulkArm=false;me.__qaBulkAtlas=null;
   enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+25);stop();
   frame++;
   return {q:frame,t:elapsed,phase:me._af285S||0,stealth:(me._af264Stealth||0)>elapsed,tunnel:(me._af285TunnelUntil||0)>elapsed,air:(me._af285AirUntil||0)>elapsed,travel:!!me._af285C?.data.travel,impactFx:af285Fx.some(f=>f.card===me.heroType&&f.k==='fx_302_earth'),grip:me._af321?.P?.m03Grip||null,bulk:me._af321?.P?.bulkGrip||null,
    atlas:me.__qaBulkAtlas??null,hp:[me.hp,target.hp],x:[me.x,target.x],duel:me._af285DuelTarget?.uid||null,duelUntil:me._af285DuelUntil||0,slow:target.slowUntil||target._af285ArrowSlow||0,hits:me._afHits||0,portal:[allySharedHP,enemySharedHP],arrow:drawn,err:window.__afLastDrawError||null};
  },
  shot(){return document.querySelector('canvas').toDataURL('image/webp',.79);}
 };
})();
