window.dotA01=(()=>{
 const id='afn_gece_yirticisi';
 function stop(){if(af316Raf)cancelAnimationFrame(af316Raf);}
 function spawn(type,team,lane,x,uid){
   const s=heroStats(type);
   return {uid,heroType:type,team,lane,x,facingDir:team==='ally'?1:-1,level:s.level,hp:3000,maxHp:3000,atk:s.atk,cd:.12,attackPeriod:s.period,isRoster:true,speed:s.speed,power:s.power,mass:s.mass,dots:{},showLabelUntil:0,spawnedAt:-20};
 }
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
   stop();window.__AF321_FORCE_2D=true;af321Mode='2d';AFNewMinions.preload(id,true);},
  ready(){draw(0);stop();return window.__AFPBattleSceneArtReady===true;},
  exercise(team,lane){
   stop();elapsed=10;last=performance.now();lastPresentedFrame=last;
   playing=true;battlePaused=false;gameSpeed=1;
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];particles=[];
   let seed=813, oldRandom=Math.random;
   Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   try {
    const dir=team==='ally'?1:-1,opp=dir===1?'enemy':'ally';
    const u=spawn(id,team,lane,.5-dir*.10,701),v=spawn('af37_orman_okcu',opp,lane,.5+dir*.08,702);
    const w=spawn('af37_orman_okcu',opp,lane,.5+dir*.17,703);
    if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
    v.speed=w.speed=0;v.mass=w.mass=.65;
    units=[u,v,w];const rows=[],frames=[];
    const cv=document.querySelector('canvas');
    const snap=(name,i)=>frames.push([name,i,cv.toDataURL('image/webp',.84)]);
    draw(0);snap('idle',0);
    let firstHit=false,firstHurt=false,special=false;
    for(let i=1;i<=240;i++){
     enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();
     if(i===1&&elapsed===10)throw Error('A01 fixture: simulation did not advance at 40 ms; '+String(window.__arenaForgeLastTickError||''));
     rows.push({t:elapsed,unit:[u.x,u.hp,u._afHits||0,u._af285S||0],target:[v.x,v.hp],alt:[w.x,w.hp],vis:u._vis?[u._vis.x,u._vis.y,u._vis.top,u._vis.px]:null,p:[allySharedHP,enemySharedHP],e:window.__afLastDrawError||null});
     if([7,15,23,31,39,47,55,63,71,79].includes(i))snap('flow',i);
     if(!firstHit&&u._afHits){firstHit=true;snap('hit',i);}
     if(!firstHurt&&u.hp<3000){firstHurt=true;snap('hurt',i);}
     if(!special&&u._af285S){special=true;snap('special',i);}
    }
    snap('end',240);
    return {rows,frames,firstHit,firstHurt,special};
   } finally{Math.random=oldRandom;stop();}
  }
 };
})();
