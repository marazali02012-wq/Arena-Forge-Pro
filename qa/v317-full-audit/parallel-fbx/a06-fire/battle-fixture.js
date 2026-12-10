window.qaFire=(()=>{
 const ID='af37_ates_elementali';
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let u,t,t2,sample=[],stones=[], marks=[], extras=[], hitCalc=[], hookCut=false;
 function unit(id,team,lane,x,uid,hp){
  const s=heroStats(id);
  return {uid,heroType:id,team,lane,x,level:s.level,hp,maxHp:hp,atk:s.atk,cd:99,attackPeriod:s.period,isRoster:true,speed:0,power:s.power,mass:s.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:team==='ally'?1:-1,_af285R:9999};
 }
 window.qaFireFrame=(state,frame,img,facing,team,atlas)=>sample.push({state,frame,facing,team,atlas,bodyHash:img.src.slice(-64)});
 window.qaFireImpact=(f,p)=>marks.push({p,a:f.a,b:f.b,lane:f.lane,x:f.x0,x1:f.x1,team:f.team,kind:f.k,age:elapsed-f.t0});
 window.qaFireTargets=(source,v)=>hitCalc.push({uids:v.map(x=>x.uid),all:units.filter(x=>x.team!==source.team).map(x=>[x.uid,x.lane,x.x,x.hp]),origin:[source.x,source.lane],team:source.team});
 window.qaFireGrave=(f,x,y)=>{if(f.heroType===ID)stones.push({team:f.team,lane:f.lane,x,y});};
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
   const dir=team==='ally'?1:-1, opp=team==='ally'?'enemy':'ally', gap=.085;
   u=unit(ID,team,lane,.5-dir*gap/2,701,kind==='grave'?1:3000);
   t=unit('af37_kilicli_asker',opp,lane,.5+dir*gap/2,702,3000);
   t2=kind==='retarget'?unit('af37_kilicli_asker',opp,lane,t.x+dir*.021,703,3000):null;
   if(kind==='cap')t.x=u.x+dir*.033;
   extras=kind==='cap'?[.056,.080,.104].map((g,i)=>unit('af37_kilicli_asker',opp,lane,u.x+dir*g,704+i,3000)):[];
   if(kind==='walk')u.speed=dir*Math.abs(heroStats(ID).speed);
   if(kind==='normal')u.cd=.2;
   u._af285R=10.20; hookCut=false; if(kind==='brittle')t.slowUntil=20;
   if(kind==='hurt'||kind==='grave')t.cd=.2;
   units=(kind==='idle'||kind==='walk')?[u]:t2?[u,t,t2]:[u,t,...extras]; draw(0);stop();
  },
  step(scenario){
   stop();
   if(!hookCut&&u._af285S===AF285_CAST&&elapsed>=u._af285A){
     if(scenario==='cut'){if(!af285Stun(t,u,1.4))throw Error('test stun failed');hookCut=true;}
     if(scenario==='miss'||scenario==='retarget'){t.lane=(t.lane+1)%3;hookCut=true;}
   }
   sample=[];stones=[];marks=[];hitCalc=[];enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+25);stop();
   return {t:elapsed,frames:sample,aux:t2?[t2.hp,t2.x,t2.lane,t2._af285BrittleUntil||0]:null,stones,marks,hitCalc,extra:extras.map(v=>[v.uid,v.hp,v.x,v.lane,Object.keys(v.dots||{}).sort()]),hookCut,alive:units.includes(u),hp:[u.hp,t.hp],xs:[u.x,t.x],burn:Object.keys(t.dots||{}).sort(),done:!!u._af285C?.done,phase:u._af285S||0,bulk:u._af321?.P?.bulkGrip||null,slow:t.slowUntil||0,root:t.rootUntil||t._af264RootUntil||0,brittle:t._af285BrittleUntil||0,cd:t.cd,hook:!!u._af285C,drag:!!(t._af285DragEnd>elapsed),attacks:[u._afHits||0,t._afHits||0],portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null};
  },
  jpg(){return document.querySelector('canvas').toDataURL('image/webp',.82);}
 };
})();

