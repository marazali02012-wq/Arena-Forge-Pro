/* Controlled offline fixture. No mutation outside its disposable battle. */
window.qaG01G02=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 let a,b,seed=0,rngCalls=0,randomSources={};
 let render=[],fx=[],frozen=[]; const drawShot=af321DrawShot; af321DrawShot=function(p,...a){if(p.color==='#b3efff')frozen.push(a);return drawShot(p,...a);}; const emit=af285Emit; af285Emit=function(k,u,o){const f=emit(k,u,o);if(k==='scout_arrow'&&u===a)fx.push([f.t0,f.x0,f.x1,f.life]);return f;};
 const skin=AF321.skin2D;AF321.skin2D=function(...args){const ok=skin.apply(this,args);if(ok&&args[7]===a)render.push('skin');return ok;};
 const bowDraw=AF321.bowCanvas;AF321.bowCanvas=function(...args){const ok=bowDraw.apply(this,args);if(ok&&args[1]?.name===a?.heroType)render.push('bow-parts');return ok;};
 const draw2D=AF321.draw2D;AF321.draw2D=function(...args){if(args[1]?.name===a?.heroType)render.push('fallback');return draw2D.apply(this,args);};
 function socket(u){
  const s=u._af321,{K,M,V}=s||{};if(!(K&&M&&V))return null;
  const R=K.rig,side=R.wh,i=side==='L'?0:1,h=R['h'+side],B=AF321.BONES;
  const hand=AF321.bonePoint(K,M,B.FA[i],h[0],h[1],V);
  const back=AF321.bonePoint(K,M,B.FA[1-i],...R[i?'hL':'hR'],V); const bow=AF321.bonePoint(K,M,B.WP[i],h[0],h[1],V);
  const gap=Math.hypot(bow[0]-hand[0],bow[1]-hand[1]);
  const detachedGap=Math.hypot(bow[0]+V[0]*5-hand[0],bow[1]-hand[1]);
  const bakedBow=R.w?.filter(q=>q.h===side&&q.t==='bow').map(q=>({box:q.box||null,poly:q.p.length}));
  let bowVerts=0;const d=K.mesh.data;for(let v=0;v<K.mesh.nv;v++){const o=v*13;if(d[o+4]===B.WP[i]&&d[o+8]>.75)bowVerts++;}
  const arrows=af323Shots.filter(p=>p.u===u).map(p=>[p.t0,p.t1,p.x0??null,p.y0??null,p.target?.uid??null,p.kind??null]);
  const resolved=af323Resolved.filter(p=>p.u===u).map(p=>[p.t0,p.t1,p.resolvedAt,!p.fizzled,p.kind??null]);
  return {side,hand,back,bow,muzzle:[u._vis?.muzzleX??null,u._vis?.muzzleY??null],fx:fx.slice(),frozen:frozen.slice(),normalPhase:s.P?.m03Grip||null,gap,detachedGap,bakedBow,bowVerts,grip:s.P?.m03Grip||null,phase:s.tau,arrows,resolved,render:render.slice()};
 }
 function make(type,team,lane,x,uid){
  const st=heroStats(type);
  return {uid,heroType:type,team,lane,x,hp:3000,maxHp:3000,atk:st.atk,cd:.20,attackPeriod:st.period,isRoster:true,speed:(team==='ally'?1:-1)*Math.abs(st.speed||.052),power:st.power,mass:st.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:team==='ally'?1:-1,_af285R:1e6};
 }
 function sample(u){
  const s=u._af321,v=u._vis,p=s?.P;
  const K=s?.K,M=s?.M,V=s?.V;
  const head=K&&M&&V?AF321.bonePoint(K,M,AF321.BONES.HEAD,K.rig.head?.[0]??K.anchor[0],K.rig.head?.[1]??K.anchor[1]-K.Hs*.78,V):null;
  return {hp:u.hp,maxHp:u.maxHp,stun:u.stunUntil||0,period:u.attackPeriod,cd:u.cd,hitFlash:u.hitFlash||0,hurt:s?.hurt??null,hurtAt:s?.hurtAt??null,wA:s?.wA??null,fx:s?.K?.name??null,x:u.x,team:u.team,dir:u.facingDir,phase:u._af285S||0,hit:u._afHits||0,hitAt:u._afHitAt||0,head,dx:p?.dx??null,root:p?.rx??null,lungeX:s?.lungeX??null,vis:v?[v.x,v.y,v.px]:null,tau:s?.tau??null};
 }
 return {
 start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena')}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false}stop();
   window.__AF321_FORCE_2D=true;af321Mode='2d';},
 ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
 setup(team,lane,s,offset){
   stop();elapsed=10;last=performance.now();lastPresentedFrame=last;
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   af330SeedRng(s);seed=s;rngCalls=0;randomSources={};Math.random=()=>{rngCalls++;const raw=(Error().stack||'').split('\n')[2]||'';const k=raw.trim().split(' (')[0].replace(/:\d+:\d+$/, '');randomSources[k]=(randomSources[k]||0)+1;seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
   const dir=team==='ally'?1:-1,opp=team==='ally'?'enemy':'ally';
   a=make('af37_orman_okcu',team,lane,.50-dir*.20,701);b=make('af37_agir_zirhli',opp,lane,.50+dir*.055,702);
   a._af285R=11.05;fx=[];b.cd+=offset;units=[a,b]; draw(0);stop();
 },
 netHost(){window.__AFPOnlineContext={active:true,authority:true,starting:false,matchId:'g06-qa-loopback'};},
 snapshot(){return window.AFPOnlineBattleInternal.createOnlineSnapshot();},
 netRemote(){window.__AFPOnlineContext={active:true,authority:false,starting:false,matchId:'g06-qa-loopback'};},
 mirror(s){stop();frozen=[];const ok=window.AFPOnlineBattleInternal.applyOnlineSnapshot(s,s.snapshotSeq);a=units.find(u=>u.uid===701);b=units.find(u=>u.uid===702);draw(.04);stop();return {ok,elapsed,at:[a?.x,b?.x],hp:[a?.hp,b?.hp],team:[a?.team,b?.team],bow:a?socket(a):null,frozen:frozen.slice()};},
 readyPair(){draw(0);return !!a?._af321?.K&&!!b?._af321?.K;},
 sample(){return {ts:elapsed,socket:socket(a),gameRng:af330State,mathRng:seed,rngCalls,randomSources:{...randomSources},a:sample(a),b:{...sample(b),slow:b._af285ArrowSlow||0},portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null}},
 step(){render=[];frozen=[];stop();enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();return this.sample()},
 shot(){return document.querySelector('canvas').toDataURL('image/webp',.81)}
 };
})();