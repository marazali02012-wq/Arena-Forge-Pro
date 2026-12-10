/* Controlled offline fixture. No mutation outside its disposable battle. */
window.qaG01G02=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 let order=[],paths=[],a,b,c,seed=0,rngCalls=0,randomSources={};
 let current=null;const original=drawHero;drawHero=function(u,...z){if(u===a||u===b||u===c)order.push([u.uid,u.lane,laneY(u.lane,laneX(u.x))]);current=u;try{return original(u,...z);}finally{current=null;}};
 const atlas=afpDrawAtlasUnit;afpDrawAtlasUnit=function(u,...z){const ok=atlas(u,...z);if(ok&&(u===a||u===b||u===c))paths.push([u.uid,'atlas-canvas']);return ok;};
 const legacy=af320DrawHeroLegacy;af320DrawHeroLegacy=function(u,...args){if(u===a||u===b||u===c)paths.push([u.uid,'legacy-canvas']);return legacy(u,...args);};
 const skin=AF321.skin2D;AF321.skin2D=function(...args){const ok=skin.apply(this,args);if(ok&&(args[7]===a||args[7]===b||args[7]===c))paths.push([args[7].uid,'rig-canvas']);return ok;};
 const draw2D=AF321.draw2D;AF321.draw2D=function(...args){if(current&&[a,b,c].includes(current))paths.push([current.uid,'rig-canvas']);return draw2D.apply(this,args);};
 function make(type,team,lane,x,uid){
  const st=heroStats(type);
  return {uid,heroType:type,team,lane,x,hp:3000,maxHp:3000,atk:st.atk,cd:.20,attackPeriod:st.period,isRoster:true,speed:(team==='ally'?1:-1)*Math.abs(st.speed||.052),power:st.power,mass:st.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:team==='ally'?1:-1,_af285R:10.9};
 }
 function sample(u){
  const s=u._af321,v=u._vis,p=s?.P;
  const K=s?.K,M=s?.M,V=s?.V;
  const head=K&&M&&V?AF321.bonePoint(K,M,AF321.BONES.HEAD,K.rig.head?.[0]??K.anchor[0],K.rig.head?.[1]??K.anchor[1]-K.Hs*.78,V):null;
  return {hp:u.hp,x:u.x,team:u.team,dir:u.facingDir,phase:u._af285S||0,hit:u._afHits||0,hitAt:u._afHitAt||0,head,dx:p?.dx??null,root:p?.rx??null,lungeX:s?.lungeX??null,vis:v?[v.x,v.y,v.px]:null,tau:s?.tau??null};
 }
 return {
 start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena')}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false}stop();
   window.__AF321_FORCE_2D=true;af321Mode='2d';},
 ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
 setup(team,lane,s){
   stop();elapsed=10;last=performance.now();lastPresentedFrame=last;
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   af330SeedRng(s);seed=s;rngCalls=0;randomSources={};Math.random=()=>{rngCalls++;const raw=(Error().stack||'').split('\n')[2]||'';const k=raw.trim().split(' (')[0].replace(/:\d+:\d+$/, '');randomSources[k]=(randomSources[k]||0)+1;seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
   const dir=team==='ally'?1:-1,opp=team==='ally'?'enemy':'ally';
   a=make('af37_tas_devi',team,1,.50-dir*.052,701);b=make('afn_zincir_kiran',opp,0,.50+dir*.092,702);c=make('afn_zincir_kiran',opp,2,.50+dir*.092,703);
   const extras=[];for(let l=0;l<3;l++){extras.push(make('af37_kilicli_asker',team,l,.5-dir*.26,710+l));extras.push(make('af37_kilicli_asker',opp,l,.5+dir*.26,720+l));}units=[a,b,c,...extras];draw(0);stop();
 },
 readyPair(){draw(0);return !!a?._vis&&!!b?._vis&&!!a?._af321?.K&&paths.some(x=>x[0]===702&&x[1]==='atlas-canvas');},
 sample(){return {ts:elapsed,order:order.slice(),paths:paths.slice(),combat:[a._afHits||0,b._afHits||0],gameRng:af330State,mathRng:seed,rngCalls,randomSources:{...randomSources},a:sample(a),b:sample(b),c:sample(c),n:units.length,portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null}},
 step(){order=[];paths=[];stop();enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();return this.sample()},
 single(which){const old=units;units=which==='both'?[a,b]:which==='none'?[]:which==='a'?[a]:[b];draw(0);const img=this.shot();units=old;return img;},
 shot(){return document.querySelector('canvas').toDataURL('image/webp',.81)}
 };
})();