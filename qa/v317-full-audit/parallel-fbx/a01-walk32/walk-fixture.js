window.qaPaws=(()=>{
 const ID='afn_gece_yirticisi';
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let u=null,draws=[],layout=[],asset='', enabled=false;
 const native=CanvasRenderingContext2D.prototype.drawImage;
 const dim=(s)=>[s.naturalWidth||s.width||0,s.naturalHeight||s.height||0];
 CanvasRenderingContext2D.prototype.drawImage=function(img,...args){
   if(enabled&&this.canvas===canvas&&img?.tagName==='IMG'&&args.length===8&&dim(img).join('x')==='1920x960'&&args[2]===240&&args[3]===240){
      const m=this.getTransform();
      if(!asset)asset=img.currentSrc||img.src;
      draws.push({args,m:[m.a,m.b,m.c,m.d,m.e,m.f],sameAsset:asset===(img.currentSrc||img.src)});
   }
   return native.call(this,img,...args);
 };
 window.qaPawsLayout=(state,frame,facing,team,x,y,px,feet,scale,w,h)=>{
   layout.push({state,frame,facing,team,x,y,px,feet,scale,w,h,groundY:laneY(u.lane,laneX(u.x))});
 };
 window.qaPawsApi={status:()=>[W,H,canvas.width,canvas.height,af321Mode,AF321.hasGL()]};
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
   stop();window.__AF321_FORCE_2D=true;af321Mode='2d';window.AFNewMinions.preload(ID,true);
  },
  ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
  setup(team,lane){
   stop();enabled=false;elapsed=10;last=performance.now();lastPresentedFrame=last;af285ResetBattleEffects();AFX.clear();
   fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   af330State=0x316;let seed=813;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   const d=team==='ally'?1:-1,s=heroStats(ID);
   u={uid:701,heroType:ID,team,lane,x:.5-d*.03,level:s.level,hp:3000,maxHp:3000,atk:s.atk,cd:99,attackPeriod:s.period,isRoster:true,speed:d*Math.abs(s.speed),power:s.power,mass:s.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:d,_af285R:9999};
   units=[u];draw(0);stop();
  },
  batch(n,show){
   const rows=[],images={};
   for(let j=0;j<n;j++){
    stop();layout=[];draws=[];enabled=true;
    enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;
    try{tick(last+16);}finally{enabled=false;stop();}
    rows.push({t:elapsed,pos:u.x,hp:u.hp,portals:[allySharedHP,enemySharedHP],layout,draws,error:window.__afLastDrawError||null});
    if(show.includes(j))images[j]=canvas.toDataURL('image/webp',.90);
   }
   return {rows,images};
  },
  asset(){return asset;}
 };
})();
