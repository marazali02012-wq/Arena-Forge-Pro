window.qaWolf=(()=>{
 const ID='afn_gece_yirticisi';
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let u,t,sample=[],stones=[],paints=[];
 window.qaPaletteDraw=f=>paints.push(f);
 function unit(id,team,lane,x,uid,hp){
  const s=heroStats(id);
  return {uid,heroType:id,team,lane,x,level:s.level,hp,maxHp:hp,atk:s.atk,cd:99,attackPeriod:s.period,isRoster:true,speed:0,power:s.power,mass:s.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:team==='ally'?1:-1,_af285R:9999};
 }
 window.qaWolfFrame=(state,frame,facing,team,x,y,px,feet,scale,hover,nativeW)=>sample.push({state,frame,facing,team,x,y,px,feet,scale,hover,nativeW,groundY:laneY(u.lane,laneX(u.x))});
 window.qaWolfGrave=(f,x,y,a)=>{if(f.heroType===ID)stones.push({team:f.team,lane:f.lane,x,y,alpha:a,life:f.life,max:f.max});};
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
   stop();if(!window.__qaTryGL){window.__AF321_FORCE_2D=true;af321Mode='2d';}window.AFNewMinions.preload(ID,true);
  },
  ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
  setup(team,lane,kind){
   stop();elapsed=10;last=performance.now();lastPresentedFrame=last;
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   af330State=0x316;let seed=813;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   const dir=team==='ally'?1:-1, opp=team==='ally'?'enemy':'ally', gap=(kind==='special'||kind==='transition')?.20:.06;
   u=unit(ID,team,lane,.5-dir*gap/2,701,kind==='grave'?1:kind==='special'?150:3000);
   t=unit('af37_kilicli_asker',opp,lane,.5+dir*gap/2,702,kind==='special'?150:3000);
   if(kind==='walk')u.speed=dir*Math.abs(heroStats(ID).speed);
   if(kind==='normal')u.cd=.2;
   if(kind==='transition'){u.speed=dir*Math.abs(heroStats(ID).speed);u.cd=.2;}
   if(kind==='special'||kind==='cut')u._af285R=10.20;
   if(kind==='hurt'||kind==='grave')t.cd=.2;
   units=(kind==='idle'||kind==='walk')?[u]:[u,t]; draw(0);stop();
  },
  step(scenario){
   stop();if(scenario==='cut'&&u._af285S===AF285_WIND&&elapsed>10.36)u.stunUntil=elapsed+1.4;sample=[];stones=[];paints=[];enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+16);stop();
   return {t:elapsed,paints,filterAfter:ctx.filter,frames:sample,stones,alive:units.includes(u),hp:[u.hp,t.hp],xs:[u.x,t.x],phase:u._af285S||0,jaw:!!u._af285C?.data?.jawStarted,captive:!!t._afp177CaptiveBy,pulls:AF285_PULLS.length,travel:!!u._af285C?.data?.travel,targetDead:!units.includes(t),offset:Math.round(1000*af285PoseDY(u,100))/1000,attacks:[u._afHits||0,t._afHits||0],portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null};
  },
  batch(scenario,steps,stepEvery,extent){
   const rows=[],shots=[];
   for(let i=0;i<steps;i++){
    const r=this.step(scenario);rows.push(r);
    if(stepEvery&&i%stepEvery===0){
     if(!extent){shots.push([i,canvas.toDataURL('image/webp',.87)]);continue}
     const c=document.createElement('canvas');c.width=extent[2];c.height=extent[3];
     const a=c.getContext('2d'), sx=canvas.width/W,sy=canvas.height/H;
     a.drawImage(canvas,extent[0]*sx,extent[1]*sy,extent[2]*sx,extent[3]*sy,0,0,...extent.slice(2));
     shots.push([i,c.toDataURL('image/webp',.88)]);
    }
   }
   return {rows,shots};
  },diagnostic(){const d=AF321.diag;return{mode:af321Mode,activeGL:AF321.hasGL(),gl:d.gl,glError:d.glError,rendererKind:d.rendererKind,drawCalls:d.drawCalls,frames:d.frames,fallback2d:d.fallback2d}},dims(){return [W,H,canvas.width,canvas.height,af321Mode,AF321.hasGL()]}
 };
})();



