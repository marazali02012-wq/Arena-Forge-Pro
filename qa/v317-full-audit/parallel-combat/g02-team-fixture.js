/* Controlled offline fixture. No mutation outside its disposable battle. */
window.qaG01G02=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 let a,b,seed=0,rngCalls=0,randomSources={},events=[];
 const taps=[[attack,"attack"],[af327AttackMods,"attackMods"],[af323ApplyHit,"applyHit"],[af327Incoming,"incoming"],[af264CombatEvent,"event"]];
 const wrap=(i,args)=>{const [fn,name]=taps[i], inv=typeof args[0]==="string";const [u,v]=inv?[args[1],args[2]]:args;const read=x=>x&&[x.uid,x.team,x.lane,x.hp,x.x];const ev={name,order:events.length,phase:elapsed,args:[read(u),read(v),inv?args[0]:args[2]],rngIn:af330State};events.push(ev);const result=fn(...args);Object.assign(ev,{after:[read(u),read(v)],rngOut:af330State,result:typeof result==="number"||typeof result==="boolean"?result:null});return result;};
 attack=(...xs)=>wrap(0,xs); af327AttackMods=(...xs)=>wrap(1,xs); af323ApplyHit=(...xs)=>wrap(2,xs); af327Incoming=(...xs)=>wrap(3,xs); af264CombatEvent=(...xs)=>wrap(4,xs);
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
   a=make('af37_kilicli_asker',team,lane,.50-dir*.105,701);b=make('af37_kilicli_asker',opp,lane,.50+dir*.105,702);const stats=heroStats("af37_kilicli_asker");a.hp=b.hp=a.maxHp=b.maxHp=stats.hp; a.cd=b.cd=.20;elapsed=0;events=[];
   units=team==="ally"?[a,b]:[b,a]; draw(0);stop();
 },
 sample(){return {ts:elapsed,gameRng:af330State,mathRng:seed,rngCalls,randomSources:{...randomSources},a:sample(a),b:sample(b),events:events.slice(),roster:units.map(x=>[x.uid,x.hp,x.x]),portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null}},
 step(){events=[];stop();enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();return this.sample()},
 shot(){return document.querySelector('canvas').toDataURL('image/webp',.81)}
 };
})();