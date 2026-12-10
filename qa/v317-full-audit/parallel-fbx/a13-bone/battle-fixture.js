window.qaBone=(()=>{
 const ID='af37_iskelet_savasci', STOP=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let G=[],near,other,events=[],graves=[],marks=[];
 function target(team,lane,x,uid){
  const s=heroStats('af37_kilicli_asker');
  return {uid,heroType:'af37_kilicli_asker',team,lane,x,hp:3000,maxHp:3000,level:s.level,atk:s.atk,cd:99,attackPeriod:s.period,isRoster:true,speed:0,power:s.power,mass:s.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:team==='ally'?1:-1,_af285R:9999};
 }
 window.qaBoneFacet=(lane,d,x,uid)=>marks.push([lane,d,x,uid]);
 window.qaBoneGrave=(f,x,y)=>{if(f.heroType===ID)graves.push([f.x,f.team,f.lane,x,y]);};
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
   STOP();window.__AF321_FORCE_2D=true;af321Mode='2d';window.AFNewMinions.preload(ID,true);
  },
  ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
  setup(team,lane,kind){
   STOP();elapsed=10;last=performance.now();lastPresentedFrame=last;
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   af330State=0x316;let seed=813;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   const d=team==='ally'?1:-1,op=team==='ally'?'enemy':'ally';
   const sx=kind==='twin'?[.5,.5-d*.052,.5-d*.105]:[.5,.5-d*.11,.5-d*.18];
   const s=heroStats(ID);
   units=[];G=af214SpawnSquad(ID,team,lane,sx,s,s.level);
   G.forEach((g,i)=>{g.uid=710+i;g.spawnedAt=-20;g.speed=0;g.cd=99;g._af285R=9999;});
   near=target(op,kind==='empty'?(lane+1)%3:lane,.5+(kind==='behind'?-d:d)*.043,720);
   other=target(op,lane,.5-d*.222,721);
   if(kind==='twin')near.x=.5-d*.026;
   if(kind==='normal'){G[0].cd=.20;near.x=.5+d*.04;}
   units.push(near,other);draw(0);STOP();
  },
  step(kind,i){
   STOP();graves=[];marks=[];
   if((i===8&&kind!=='normal')||(kind==='twin'&&i===14)){
    const u=G[i===14?1:0];
    af327DealDamage(u,9000,{source:near,team:near.team,key:near.heroType,kind:'spell'});
   }
   enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+25);STOP();
   events=af285Fx.filter(f=>f.k==='bone_wall'&&f.card===ID).map(f=>[f.id,f.x0,f.lane,f.team,f.t0]);
   return {t:elapsed,graves,marks,events,members:G.map(u=>[u.uid,u.hp,u.x,u.lane,u.atk,units.includes(u),!!u._af285DeathDone,u._afHits||0,u._af321?.P?.bulkGrip||null]),target:[near.hp,near.x,near.lane,other.hp],portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null};
  },
  jpg(){return document.querySelector('canvas').toDataURL('image/webp',.86);}
 };
})();
