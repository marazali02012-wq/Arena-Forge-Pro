window.qaPuppet=(()=>{
 const ID='afn_kirik_kuklaci';
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let u,t,ally,glyph=[],sample=[],stones=[], marks=[], hookCut=false;
 function unit(id,team,lane,x,uid,hp){
  const s=heroStats(id);
  return {uid,heroType:id,team,lane,x,level:s.level,hp,maxHp:hp,atk:s.atk,cd:99,attackPeriod:s.period,isRoster:true,speed:0,power:s.power,mass:s.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:team==='ally'?1:-1,_af285R:9999};
 }
 window.qaPuppetFrame=(state,frame,img,facing,team,atlas)=>sample.push({state,frame,facing,team,atlas,bodyHash:img.src.slice(-64)});
 window.qaPuppetAnchor=(kind,A,B,P,d,p,frame)=>marks.push({kind,A,B,x:P.x,y:P.y,px:P.px,d,p,frame});
 window.qaPuppetGlyph=(f,fr,x,track)=>glyph.push({x,fr,owner:track?.t?.uid??null,tgtX:laneX(t.x),tgt:t.uid,tgtLane:t.lane,decoy:ally.uid,decoyX:laneX(ally.x),lane:f.lane});
 window.qaPuppetGrave=(f,x,y)=>{if(f.heroType===ID)stones.push({team:f.team,lane:f.lane,x,y});};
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
   ally=unit('af37_lav_golemi',team,lane,t.x,710,3000);ally.isBarrier=true;
   if(kind==='walk')u.speed=dir*Math.abs(heroStats(ID).speed);
   if(kind==='normal')u.cd=.2;
   u._af285R=10.20; hookCut=false;
   if(kind==='hurt'||kind==='grave')t.cd=.2;
   units=(kind==='idle'||kind==='walk')?[u]:kind==='overlap'?[u,ally,t]:[u,t]; draw(0);stop();
  },
  step(scenario){
   stop();
   if(!hookCut&&u._af285S===AF285_CAST&&elapsed-u._af285A>.06){
     if(scenario==='cut'){if(!af285Stun(t,u,1.4))throw Error('test stun failed');hookCut=true;}
     if(scenario==='miss'){t.lane=(t.lane+1)%3;hookCut=true;}
   }
   if(!hookCut&&scenario==='pull-cut'&&t._af285DragEnd>elapsed&&Math.abs(t.x-(.5+(u.team==='ally'?1:-1)*.11))>.008){
     if(!af285Stun(t,u,1.4))throw Error('pull-cut stun failed');hookCut=true;
   }
   glyph=[];sample=[];stones=[];marks=[];enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+25);stop();
   return {t:elapsed,frames:sample,stones,marks,glyph,netGlyph:af285NetFx().filter(f=>f.card===ID&&f.k==='sheetfx'&&f.a===28),hookCut,alive:units.includes(u),hp:[u.hp,t.hp],xs:[u.x,t.x],phase:u._af285S||0,cd:t.cd,hook:!!u._af285C,drag:!!(t._af285DragEnd>elapsed),attacks:[u._afHits||0,t._afHits||0],portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null};
  },
  jpg(){return document.querySelector('canvas').toDataURL('image/webp',.82);}
 };
})();
