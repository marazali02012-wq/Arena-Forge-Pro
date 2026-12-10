window.qaWolf=(()=>{
 const ID='af37_orman_ruhu';
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let u, allies, sample=[], stones=[], shifted=false;
 function unit(id,team,lane,x,uid,hp){
  const s=heroStats(id);
  return {uid,heroType:id,team,lane,x,level:s.level,hp,maxHp:hp,atk:s.atk,cd:99,attackPeriod:s.period,isRoster:true,speed:0,power:s.power,mass:s.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:team==='ally'?1:-1,_af285R:9999};
 }
 window.qaWolfFrame=(state,frame,facing,team,x,y,px,feet,scale,hover,nativeW)=>sample.push({state,frame,facing,team,x,y,px,feet,scale,hover,nativeW,groundY:laneY(u.lane,laneX(u.x))});
 window.qaSkeletonMesh=(K,M,env,x,y)=>sample.push({rig:K.name,items:K.items.length,mode:af321Mode,facing:env.facing,x,y,px:env.pxCss,wind:!!env.stun,frames:K.frames?.length||null,groundY:laneY(u.lane,laneX(u.x)),dv:y-laneY(u.lane,laneX(u.x))});
 window.qaWolfGrave=(f,x,y,a)=>{if(f.heroType===ID)stones.push({team:f.team,lane:f.lane,x,y,alpha:a,life:f.life,max:f.max});};
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
   stop();window.__AF321_FORCE_2D=true;af321Mode='2d';
  },
  ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
  setup(team,lane,kind){
   stop();elapsed=10;last=performance.now();lastPresentedFrame=last;
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   af330State=0x316;let seed=813;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   const dir=team==='ally'?1:-1, opp=team==='ally'?'enemy':'ally';
   u=unit(ID,team,lane,.5-dir*.08,701,3000);
   function mk(uid,gap,max,hp,faction=team,path=lane){
    const x=unit('af37_kilicli_asker',faction,path,u.x+dir*gap,uid,max);x.hp=hp;return x;
   }
   allies=[mk(702,.05,500,kind==='none'?375:200),mk(703,.11,150,kind==='none'?113:95),
      mk(704,.07,400,300),mk(705,.08,500,80,team,(lane+1)%3),mk(706,.18,500,50),mk(707,.055,500,45,opp)];
   u._af285R=10.20;shifted=false;units=[u,...allies];draw(0);stop();
  },
  step(scenario){
   stop();
   if(!shifted&&((scenario==='wind-depart'&&u._af285S===AF285_WIND&&elapsed-u._af285A>.09)||(scenario==='cast-depart'&&u._af285S===AF285_CAST&&elapsed-u._af285A>.065))){
    allies[0].lane=(u.lane+1)%3;shifted=true;
   }
   sample=[];stones=[];enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+25);stop();
   return {t:elapsed,frames:sample,shifted,target:u._af285C?.t?.uid||null,phase:u._af285S||0,caster:[u.hp,u.maxHp,u.lane], allies:allies.map(x=>({uid:x.uid,hp:x.hp,max:x.maxHp,lane:x.lane,x:x.x,hot:x.hot||0,hotUntil:x.hotUntil||0,vine:x._af285VineEnd||0})),portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null};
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
  },dims(){return [W,H,canvas.width,canvas.height,af321Mode,AF321.hasGL()]}
 };
})();



