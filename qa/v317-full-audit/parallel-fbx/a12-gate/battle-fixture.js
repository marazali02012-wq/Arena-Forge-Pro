window.qaGate=(()=>{
 const ID='afn_kapi_ustasi';
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let u,t,t2,sample=[],stones=[], marks=[], extras=[], hitCalc=[], hookCut=false;
 function unit(id,team,lane,x,uid,hp){
  const s=heroStats(id);
  return {uid,heroType:id,team,lane,x,level:s.level,hp,maxHp:hp,atk:s.atk,cd:99,attackPeriod:s.period,isRoster:true,speed:0,power:s.power,mass:s.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:team==='ally'?1:-1,_af285R:9999};
 }
 window.qaGateFrame=(state,frame,img,facing,team,atlas)=>sample.push({state,frame,facing,team,atlas,bodyHash:img.src.slice(-64)});
 window.qaGateImpact=(f,p)=>marks.push({p,a:f.a,b:f.b,lane:f.lane,x:f.x0,x1:f.x1,team:f.team,kind:f.k,age:elapsed-f.t0});
 window.qaGateRows=(v)=>hitCalc.push(...v);
 window.qaGateGrave=(f,x,y)=>{if(f.heroType===ID)stones.push({team:f.team,lane:f.lane,x,y});};
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
   stop();window.__AF321_FORCE_2D=true;af321Mode='2d';window.AFNewMinions.preload(ID,true);
  },
  ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
  setup(team,lane,kind){
   stop();elapsed=10;last=performance.now();lastPresentedFrame=last;
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   af330State=0x316;let seed=813;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   const dir=team==='ally'?1:-1,opp=team==='ally'?'enemy':'ally';
   u=unit(ID,team,lane,.5-dir*.06,701,3000);
   t=unit('af37_kilicli_asker',team,lane,.5+dir*.02,702,1500);
   t2=null; extras=[];
   const hp=kind.startsWith('portal')?39819-49:39819;
   allySharedHP=team==='ally'?hp:39819;enemySharedHP=team==='enemy'?hp:39819;allyLaneHP.fill(allySharedHP);enemyLaneHP.fill(enemySharedHP);
   u._af285R=10.20;hookCut=false;
   units=kind.startsWith('portal')?[u]:[u,t];draw(0);stop();
  },
  step(scenario){
   stop();
   if(!hookCut&&u._af285S===AF285_CAST&&elapsed>=u._af285A){
     if(scenario==='ward-lost')t.lane=(t.lane+1)%3;
     if(scenario==='portal-cross')u.lane=(u.lane+1)%3;
     if(scenario==='portal-full'){
       if(u.team==='ally'){allySharedHP=39819;allyLaneHP.fill(39819);}
       else {enemySharedHP=39819;enemyLaneHP.fill(39819);}
     }
     hookCut=true;
   }
   sample=[];stones=[];marks=[];hitCalc=[];enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+25);stop();
   return {t:elapsed,marks,hitCalc,portal:[allySharedHP,enemySharedHP],lanes:[allyLaneHP.slice(),enemyLaneHP.slice()], x:u.x, casterLane:u.lane,target:[t.x,t.lane,t.hp,t.absorb||0,t.absorbUntil||0],castLane:u._af285C?.lane??null,phase:u._af285S||0,done:!!u._af285C?.done,hookCut,err:window.__afLastDrawError||null};
  },
  jpg(){return document.querySelector('canvas').toDataURL('image/webp',.82);}
 };
})();

