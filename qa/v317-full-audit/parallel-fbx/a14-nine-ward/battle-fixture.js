window.qaWard=(()=>{
 const ID='af37_iskelet_kalkanli', STOP=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let G=[],near,marks=[],graves=[],targetMember;
 window.qaWardDome=(u,frame)=>{if(u.heroType===ID)marks.push([u.uid,u.lane,frame,u.hp,u.absorb]);};
 window.qaWardGrave=(f,x,y)=>{if(f.heroType===ID)graves.push([f.x,f.team,f.lane,x,y]);};
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
   STOP();window.__AF321_FORCE_2D=true;af321Mode='2d';window.AFNewMinions.preload(ID,true);
  },
  ready(){draw(0);return af285DomeImg(2)&&window.__AFPBattleSceneArtReady===true;},
  setup(team,lane){
   STOP();elapsed=10;last=performance.now();lastPresentedFrame=last;
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   af330State=0x316;let seed=813;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   const d=team==='ally'?1:-1,op=team==='ally'?'enemy':'ally',s=heroStats(ID);
   units=[];G=af214SpawnSquad(ID,team,lane,[...Array(9)].map((_,i)=>.47+d*[.038,0,-.038][i%3]),s,s.level);
   G.forEach((g,i)=>{g.uid=710+i;g.spawnedAt=-20;g.speed=0;g.cd=99;g._af285R=9999;});
   targetMember=G.find(g=>g.lane===lane);
   targetMember._af285R=10.20;
   const ss=heroStats('af37_kilicli_asker');
   near={uid:720,heroType:'af37_kilicli_asker',team:op,lane,x:targetMember.x+d*.088,level:ss.level,hp:3000,maxHp:3000,atk:ss.atk,cd:99,attackPeriod:ss.period,isRoster:true,speed:0,power:ss.power,mass:ss.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:-d,_af285R:9999};
   units.push(near);draw(0);STOP();
  },
  step(kind,i){
   STOP();graves=[];marks=[];
   if(i===24){
    if(!(targetMember.absorb>1))throw Error('fixture requires real preexisting Bone Wall');
    af327DealDamage(targetMember,kind==='kill'?9000:1,{source:near,team:near.team,key:near.heroType,kind:'spell'});
   }
   enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+25);STOP();
   return {t:elapsed,graves,marks,protected:targetMember.uid, members:G.map(u=>[u.uid,u.hp,u.maxHp,u.x,u.lane,u.absorb||0,u.absorbUntil||0,units.includes(u),u._af321?.P?.bulkGrip||null]), portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null};
  },
  jpg(){return document.querySelector('canvas').toDataURL('image/webp',.86);}
 };
})();
