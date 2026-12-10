window.qaRoot=(()=>{
 const ID='afn_kok_titani', stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let u,vs,ally,marks=[],poses=[],cut=false, kind;
 function unit(id,team,lane,x,uid){
  const s=heroStats(id);
  return {uid,heroType:id,team,lane,x,level:s.level,hp:3000,maxHp:3000,atk:s.atk,cd:99,attackPeriod:s.period,isRoster:true,speed:0,power:s.power,mass:s.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:team==='ally'?1:-1,_af285R:9999};
 }
 window.qaRootPose=(state,frame,facing,extra)=>poses.push({state,frame,facing,shear:extra?.x??null,anchorY:extra?.y??null});
 window.qaRootFx=(f,from,to,frame,t,pos,c)=>marks.push({from,to,frame,uid:t?.uid??null,lane:f.lane,x:f.x0,pos:[pos.x,pos.y,pos.px],ground:[c.x,c.y,c.px]});
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
   stop();window.__AF321_FORCE_2D=true;af321Mode='2d';window.AFNewMinions.preload(ID,true);
  },
  ready(){draw(0);return window.__AFPBattleSceneArtReady===true&&!!af285FxImg('fx_vines12');},
  setup(team,lane,scene){
   stop();elapsed=10;last=performance.now();lastPresentedFrame=last;
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   af330State=0x316;let seed=813;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   const dir=team==='ally'?1:-1, opp=team==='ally'?'enemy':'ally';
   u=unit(ID,team,lane,.4*dir+(dir===1?0:1),701);
   vs=[.109,.128,.150,.173,.196].map((g,i)=>unit('af37_kilicli_asker',opp,lane,u.x+dir*g,702+i));
   vs.push(unit('af37_kilicli_asker',opp,(lane+1)%3,vs[0].x,707));
   ally=unit('afn_kok_titani',team,lane,vs[0].x,710);ally.isBarrier=true;
   u._af285R=10.20;cut=false;kind=scene;
   if(scene==='immune')vs[0].immuneUntil=20;
   units=scene==='overlap'?[u,ally,...vs]:[u,...vs];
   draw(0);stop();
  },
  step(){
   stop();
   if(!cut&&kind==='miss'&&u._af285S===AF285_CAST){
     for(const v of vs.slice(0,5))v.lane=(u.lane+1)%3;
     cut=true;
   }
   poses=[];marks=[];enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+25);stop();
   return {t:elapsed,poses,marks,lane:u.lane,team:u.team,cx:u.x,
     vs:vs.map(v=>[v.uid,v.hp,v.x,v.lane,v._af264RootUntil||0]),ally:[ally.uid,ally.hp,ally.x,ally._af264RootUntil||0],
     phase:u._af285S||0,attacks:u._afHits||0,portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null};
  },
  jpg(){return document.querySelector('canvas').toDataURL('image/webp',.82);}
 };
})();
