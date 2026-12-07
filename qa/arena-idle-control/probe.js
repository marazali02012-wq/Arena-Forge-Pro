/* Isolated QA hook, inserted in the emulator APK only. Actual game tick uses physical elapsed time in this WebView; never stepped manually. */
window.afNativeBattleQA=(()=>{
 const original=draw;
 let storedBounds=0,rawBounds=0;
 const boundsReader=af320MeasureCatalog;
 af320MeasureCatalog=function(...a){const r=boundsReader.apply(this,a);if(r)storedBounds++;else rawBounds++;return r;};
 let phases=null,lastDrawWall=0,tickDrawMs=0;
 const slowTick=[];
 const timePart=(name,fn)=>function(...args){
   if(!phases)return fn.apply(this,args);
   const t=performance.now();try{return fn.apply(this,args);}
   finally {phases[name]=(phases[name]||0)+performance.now()-t;}
 };
 if(typeof drawBackground==='function')drawBackground=timePart('background',drawBackground);
 if(typeof drawHero==='function')drawHero=timePart('unit-art',drawHero);
 if(typeof af321Flush==='function')af321Flush=timePart('gpu-composite',af321Flush);
 if(typeof drawCombatTexts==='function')drawCombatTexts=timePart('combat-text',drawCombatTexts);
 if(typeof afp295DrawLive==='function')afp295DrawLive=timePart('arena-live',afp295DrawLive);
 const oldTick=tick;
 tick=function(...args){
   if(!active)return oldTick.apply(this,args);
   const t=performance.now();tickDrawMs=0;
   try{return oldTick.apply(this,args);}
   finally{
     const ms=performance.now()-t;
     if(ms>=50&&slowTick.length<120)slowTick.push({at:+(t-askedAt).toFixed(1),ms:+ms.toFixed(1),draw:+tickDrawMs.toFixed(1),other:+Math.max(0,ms-tickDrawMs).toFixed(1)});
   }
 };
 const battleHeartbeat=[];
 const renderIntervals=[],rafIntervals=[],slowDraw=[],slowFrames=[],longTasks=[];
 try{new PerformanceObserver(list=>{if(!active)return;for(const e of list.getEntries())if(longTasks.length<80)longTasks.push({at:+(e.startTime-askedAt).toFixed(1),ms:+e.duration.toFixed(1)});}).observe({entryTypes:['longtask']});}catch(_){}
 let active=false,askedAt=0,battleTimerLast=0,battleTimer=null,firstPaint=null,lastPaint=null,lastRaf=null,id=0,deploys=0,peak=0,contacts=0,initialEnemy=null,firstBotAt=null,firstEnemyAt=null,originalCommands=af330Command;
 const now=()=>performance.now();
 af330Command=function(cmd){
   const r=originalCommands.apply(this,arguments);
   if(active&&r?.ok&&cmd?.side==='enemy'&&cmd.type==='playCard'&&firstBotAt===null)firstBotAt=elapsed;
   return r;
 };
 draw=function(...args){
   const before=now();const oldPhases=phases;phases=active?{}:null;
   let value,measured;try{value=original.apply(this,args);}finally{measured=phases;phases=oldPhases;}
   lastDrawWall=now()-before;tickDrawMs+=lastDrawWall;
   if(active&&playing&&!battlePaused&&window.__AFPBattleSceneFrameReady){
     const t=now();if(t-before>=50&&slowDraw.length<80)slowDraw.push({at:+(before-askedAt).toFixed(1),ms:+(t-before).toFixed(1),parts:measured});if(firstPaint===null)firstPaint=t-askedAt;
     if(lastPaint!==null&&t-askedAt>2000)renderIntervals.push(t-lastPaint);
     lastPaint=t;
   }
   return value;
 };
 const load=()=>{
   const cards=battleHandSlots.map(id=>({id,t:battleCardMap[id]?.type})).filter(x=>x.t&&af334CardCost(x.t,'ally')<=gold+.00001);
   if(!cards.length)return;
   const targets=units.filter(u=>u.team==='enemy'&&u.hp>0&&!u.isBarrier);
   const lane=targets[0]?.lane??(deploys%3);
   for(const c of cards)for(const l of [lane,(lane+1)%3,(lane+2)%3]){
     const r=af330Command({type:'playCard',cardId:c.id,side:'ally',commandId:'native-qa-'+(++id),lane:l,x:.46});
     if(r?.ok){deploys++;return;}
   }
 };
 const frame=t=>{
   if(!active)return;
   if(lastRaf!==null&&t-askedAt>2000){const gap=t-lastRaf;rafIntervals.push(gap);if(gap>=100&&slowFrames.length<80)slowFrames.push({at:+(lastRaf-askedAt).toFixed(1),ms:+gap.toFixed(1)});}
   lastRaf=t;peak=Math.max(peak,units.filter(x=>x.hp>0).length);
   if(firstEnemyAt===null&&units.some(u=>u.team==='enemy'&&u.hp>0&&!u.isCommander&&!u.isTower&&!u._afTower&&!u.isHero&&!u.isBarrier))firstEnemyAt=elapsed;
   contacts=Math.max(contacts,units.reduce((s,x)=>s+(x._afHits||0),0));
   if(t-askedAt<27500)requestAnimationFrame(frame);
 };
 const stats=a=>{
   const n=a.length,s=a.slice().sort((a,b)=>a-b),pct=p=>n?+s[Math.floor((n-1)*p)].toFixed(2):null;
   return {n,p50:pct(.5),p95:pct(.95),p99:pct(.99),over50:s.filter(x=>x>50).length,max:pct(1)};
 };
 return {
   start(forceCanvas,classic){
     if(active||playing)throw Error('battle already started');
     window.__afSeed=51150;let seed=51150;
     Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
     window.__AFPOnlineContext=null;window.__AF321_FORCE_2D=!!forceCanvas;
     const types=['af37_agir_zirhli','af37_kizil_duellocu','af37_arbaletci','af37_kilicli_asker','af37_savasci_mizrakci','af37_dovus_ustasi','af37_isik_okcusu','af37_buz_sovalyesi','af37_buz_muhafizi','af37_okcu','af37_kocbasi','af37_alev_muhafizi'];
     profile.unlocked=profile.unlocked||{};profile.heroLevels=profile.heroLevels||{};
     for(const type of types){profile.unlocked[type]=true;profile.heroLevels[type]=14;}
     preparedDeckTypes=types.slice();
     window.__AFPDisguisedArena=!classic;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
     active=true;askedAt=now();
     try{if(classic)startGame('arena');else window.AFPOnlineBattleInternal.startDisguisedArena();}
     finally{window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}
     if(!playing)throw Error('Arena engine did not enter a local match');
     initialEnemy=enemySharedHP;
     requestAnimationFrame(frame);battleTimerLast=now();
     battleTimer=setInterval(()=>{const t=now();if(!active||!playing||t-askedAt>27500){clearInterval(battleTimer);return;}if(t-askedAt>2000)battleHeartbeat.push(t-battleTimerLast);battleTimerLast=t;},50);
     const h=setInterval(()=>{if(!active||!playing||now()-askedAt>=26500){clearInterval(h);return;}if(window.__AFPBattleSceneFrameReady&&!battlePaused)load();},410);
     return {mode:gameMode,kind:af35MatchKind,forcedCanvas:!!forceCanvas,low:LOW_POWER_DEVICE,trophyTint:window.__AFP_TROPHY_ARENA_VIBRANCE===true};
   },
   idleControl:(ms=15000)=>new Promise(resolve=>{
     if(playing||active)throw Error('idle must be measured before battle');
     const r=[], timers=[],tasks=[],beg=now();let wasHidden=document.hidden;
     let prevRaf=null,prevTimer=beg,rafId=0;
     const observer=typeof PerformanceObserver==='function'?new PerformanceObserver(l=>{
       for(const x of l.getEntries())if(tasks.length<60)tasks.push({at:+(x.startTime-beg).toFixed(1),ms:+x.duration.toFixed(1)});
     }):null;
     try{observer?.observe({entryTypes:['longtask']});}catch(_){}
     const pulse=t=>{if(prevRaf!==null)r.push(t-prevRaf);prevRaf=t;wasHidden=wasHidden||document.hidden;rafId=requestAnimationFrame(pulse);};
     rafId=requestAnimationFrame(pulse);
     const heartbeat=setInterval(()=>{const t=now();timers.push(t-prevTimer);prevTimer=t;wasHidden=wasHidden||document.hidden;},50);
     setTimeout(()=>{
       clearInterval(heartbeat);cancelAnimationFrame(rafId);observer?.disconnect();
       resolve({wall:now()-beg,raf:stats(r),timers:stats(timers),tasks,hidden:wasHidden,playing,drawErrors:window.__afDrawErrors||0});
     },ms);
   }),
   snapshot:()=>({elapsed:+elapsed.toFixed(3),mode:gameMode,playing,paused:battlePaused,firstGameDrawMs:firstPaint===null?null:+firstPaint.toFixed(2),draw:stats(renderIntervals),raf:stats(rafIntervals),slowDraw,slowFrames,longTasks,slowTick,heartbeat:stats(battleHeartbeat),boundsReads:{stored:storedBounds,raw:rawBounds},peak,contacts,deploys,firstBotAt,firstEnemyAt,initialEnemy,enemyHP:enemySharedHP,drawErrors:window.__afDrawErrors||0,engineErrors:window.__arenaForgeTickErrors||0,renderer:af321Mode,glDecision:{kind:AF321.diag.rendererKind||null,reason:AF321.diag.glError||null},canvas:[canvas.width,canvas.height],screen:[W,H],outline:AF321.partOutlineStats?.()||null}),
 };
})();
