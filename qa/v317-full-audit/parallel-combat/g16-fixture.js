/* Controlled offline fixture. No mutation outside its disposable battle. */
window.qaG01G02=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 let a,b,c,active=null,log=[],strokes=[],seed=0,rngCalls=0,randomSources={};
 const bone=AF285_VFX.bone_wall;
 const archivedColors=['#613019','#ffb23b','#fff4cc'];
 const hasArchivedPath=archivedColors.some(c=>String(bone).toLowerCase().includes(c));
 AF285_VFX.bone_wall=function(f,p){if(f.card!=='af37_kilicli_asker')return bone(f,p);log.push(['boneRender',f.k]);active='m01-bone';try{return bone(f,p);}finally{active=null;}};
 const oldTrail=af321DrawTrails;af321DrawTrails=function(){active='blade-trail';try{return oldTrail();}finally{active=null;}};
 const stroke=ctx.stroke.bind(ctx);ctx.stroke=function(...args){if(active)strokes.push([active,String(ctx.strokeStyle).toLowerCase()]);return stroke(...args);};
 const emit=af285Emit;af285Emit=function(k,u,...z){if(u===a)log.push(['ownEmit',k]);return emit(k,u,...z);};
 const combat=af264CombatEvent;af264CombatEvent=function(k,u,v,...z){if(k==='damaged'&&(v===a||v===c)&&u===b)log.push(['hit',v.uid,z[0],z[1]]);return combat(k,u,v,...z);};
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
   a=make('af37_kilicli_asker',team,lane,.50-dir*.035,701);
   b=make('af37_agir_zirhli',opp,lane,.50+dir*.017,702);
   c=make('af37_agir_zirhli',team,lane,.50-dir*.065,703);
   a._af285R=11.15; b.cd=c.cd=1e6;b.speed=c.speed=0;
   units=[a,b,c];draw(0);stop();
 },
 readyPair(){draw(0);return !!a?._af321?.K&&!!b?._af321?.K;},
 sample(){return {ts:elapsed,log:log.slice(),strokes:strokes.slice(),trailCounts:units.map(u=>[u.uid,u._af321?.trail?.length||0]),hasArchivedPath, ownShots:af323Shots.filter(f=>f.u===a).length,gameRng:af330State,mathRng:seed,rngCalls,randomSources:{...randomSources},a:sample(a),b:sample(b),portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null}},
 step(){strokes=[];log=[];stop();enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();return this.sample()},
 shot(){return document.querySelector('canvas').toDataURL('image/webp',.81)}
 };
})();
