/* Controlled offline fixture. No mutation outside its disposable battle. */
window.qaG01G02=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 let a,b,ev=[],bodies=[],graves=[],corpse=[];
 const heroPaint=drawHero;drawHero=function(u,...xs){bodies.push([u.uid,u.heroType||u.enemyType]);return heroPaint(u,...xs);};
 const grave=af311DrawGrave;af311DrawGrave=function(f,x,y,alpha){graves.push([f.graveId,f.team,f.lane,f.x,x,y,alpha]);return grave(f,x,y,alpha);};
 const pose=AF321.pose;AF321.pose=function(K,st,env){if(env.dead)corpse.push(K.name);return pose(K,st,env);};
 const death=af264CombatEvent;af264CombatEvent=function(k,u,v,...z){if(u===a||v===a)ev.push([k,u?.uid,v?.uid,...z.filter(p=>typeof p==='number'||typeof p==='string')]);return death(k,u,v,...z);};
 let seed=0,rngCalls=0,randomSources={};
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
 setup(team,lane,s,kind){
   stop();elapsed=10;last=performance.now();lastPresentedFrame=last;
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   af330SeedRng(s);seed=s;rngCalls=0;randomSources={};Math.random=()=>{rngCalls++;const raw=(Error().stack||'').split('\n')[2]||'';const k=raw.trim().split(' (')[0].replace(/:\d+:\d+$/, '');randomSources[k]=(randomSources[k]||0)+1;seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
   const dir=team==='ally'?1:-1,opp=team==='ally'?'enemy':'ally';
   a=make(kind,team,lane,.50-dir*.095,701);b=make('af37_kilicli_asker',opp,lane,.50+dir*.095,702);a.hp=8; a.atk=0;a.cd=1e6;b.cd=.20;
   units=[a,b]; draw(0);stop();
 },
 readyPair(){draw(0);return !!a?._af321?.K&&!!b?._af321?.K;},
 sample(){return {ts:elapsed,ev:ev.slice(),graves:graves.slice(),bodies:bodies.slice(),corpse:corpse.slice(),gone:!units.includes(a),fallen:fallenUnits.map(f=>[!!f.grave,f.heroType,f.x,f.life,f.max,f._af310VisualDX||0]),gameRng:af330State,mathRng:seed,rngCalls,randomSources:{...randomSources},a:sample(a),b:sample(b),portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null}},
 step(){ev=[];graves=[];bodies=[];corpse=[];stop();enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();return this.sample()},
 shot(){return document.querySelector('canvas').toDataURL('image/webp',.81)}
 };
})();
