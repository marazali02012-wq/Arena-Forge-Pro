/* Controlled offline fixture. No mutation outside its disposable battle. */
window.qaG01G02=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 let a,b,logs=[],paint=[],portalStack=[],inc=false,seed=0,rngCalls=0,randomSources={};
 const display=drawCombatTexts;drawCombatTexts=function(...q){inc=true;try{return display(...q);}finally{inc=false;}};
 const stroke=ctx.strokeText.bind(ctx);ctx.strokeText=function(t,x,y,...q){if(inc){const m=ctx.measureText(t);const l=ctx.lineWidth/2;paint.push({t,x,y,alpha:ctx.globalAlpha,rect:[x-m.actualBoundingBoxLeft-l,y-m.actualBoundingBoxAscent-l,x+m.actualBoundingBoxRight+l,y+m.actualBoundingBoxDescent+l]});}return stroke(t,x,y,...q);};
 const add=addCombatText;addCombatText=function(x,y,t,...z){const n=combatTexts.length;const near=x===W*.92||x===W*.08;const result=add(x,y,t,...z);const info=[x,y,String(t),n,combatTexts.length];logs.push(info);if(near&&/^-[0-9]+$/.test(t))portalStack.push(info);return result;};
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
   const dir=team==='ally'?1:-1;
   const ids=['af37_orman_okcu','af37_kesifci','af37_orman_avcisi','af37_ates_buyucusu','af37_mavi_buyucu','af37_kilicli_asker'];
   const actors=ids.map((type,i)=>make(type,team,lane,dir>0?.878+i*.013:.122-i*.013,701+i));
   const second=ids.map((type,i)=>make(type,team,1,dir>0?.864+i*.014:.136-i*.014,711+i));
   const extras=Array.from({length:3},(_,i)=>make('af37_tas_devi',team,0,.18+(i%4)*.07,801+i));
   for(const u of extras){u.cd=1e6;u.atk=0;u.speed=0;}
   [a,b]=actors;units=[...actors,...second,...extras];draw(0);stop();
 },
 readyPair(){draw(0);return !!a?._af321?.K&&!!b?._af321?.K;},
 sample(){return {ts:elapsed,log:logs.slice(),paint:paint.slice(),portalStack:portalStack.slice(),units:units.length,health:[allyTowerHP.slice(),enemyHP.slice()],queue:combatTexts.length,stats:[matchStats.towerDamage||0,matchStats.portalTaken||0],gameRng:af330State,mathRng:seed,rngCalls,randomSources:{...randomSources},a:sample(a),b:sample(b),portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null}},
 step(){logs=[];paint=[];portalStack=[];stop();enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();return this.sample()},
 shot(){return document.querySelector('canvas').toDataURL('image/webp',.81)}
 };
})();