window.qaHook=(()=>{
 const ID='afn_zincir_kiran';
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let u,t,sample=[],stones=[], marks=[], hookCut=false;
 function unit(id,team,lane,x,uid,hp){
  const s=heroStats(id);
  return {uid,heroType:id,team,lane,x,level:s.level,hp,maxHp:hp,atk:s.atk,cd:99,attackPeriod:s.period,isRoster:true,speed:0,power:s.power,mass:s.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:team==='ally'?1:-1,_af285R:9999};
 }
 window.qaHookFrame=(state,frame,img,facing,team,atlas)=>sample.push({state,frame,facing,team,atlas,bodyHash:img.src.slice(-64)});
 window.qaHookAnchor=(kind,A,B,P,d,progress,dx,dy,frame,finish,mx,my)=>marks.push({kind,A,B,x:P.x,y:P.y,px:P.px,d,progress,dx,dy,frame,finish,mx,my});
 window.qaHookHead=(id,x,y,px)=>marks.push({kind:'head',id,x,y:y-px*.43});
 window.qaHookStrike=(t,absorbed)=>marks.push({kind:'strike',uid:t.uid,x:t.x,absorbed});
 window.qaHookGrave=(f,x,y)=>{if(f.heroType===ID)stones.push({team:f.team,lane:f.lane,x,y});};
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
   const dir=team==='ally'?1:-1, opp=team==='ally'?'enemy':'ally', gap=.22;
   u=unit(ID,team,lane,.5-dir*gap/2,701,kind==='grave'?1:3000);
   t=unit('af37_kilicli_asker',opp,lane,.5+dir*gap/2,702,3000);
   if(kind==='walk')u.speed=dir*Math.abs(heroStats(ID).speed);
   if(kind==='normal')u.cd=.2;
   u._af285R=10.20; hookCut=false;
   if(kind==='hurt'||kind==='grave')t.cd=.2;
   units=(kind==='idle'||kind==='walk')?[u]:[u,t]; draw(0);stop();
  },
  step(scenario){
   stop();
   if(!hookCut&&u._af285C?.data?.hook&&elapsed-u._af285C.data.hook.at>.06){
     if(scenario==='cut'){u.stunUntil=elapsed+1.4;hookCut=true;}
     if(scenario==='miss'){t.lane=(t.lane+1)%3;hookCut=true;}
   }
   sample=[];stones=[];marks=[];enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+25);stop();
   return {t:elapsed,frames:sample,stones,marks,hookCut,alive:units.includes(u),hp:[u.hp,t.hp],xs:[u.x,t.x],phase:u._af285S||0,hook:!!u._af285C?.data?.hook,drag:!!(t._af285DragEnd>elapsed),attacks:[u._afHits||0,t._afHits||0],portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null};
  },
  jpg(){return document.querySelector('canvas').toDataURL('image/webp',.82);}
 };
})();
