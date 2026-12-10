/* Controlled offline fixture. No mutation outside its disposable battle. */
window.qaG01G02=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 let a,b,log=[],seed=0,rngCalls=0,randomSources={};
 let ops=[],tracking=false,sp=null,baseSpeed=0,counter=0;
 const capture=document.createElement('canvas');capture.width=230;capture.height=222;
 const g=capture.getContext('2d',{willReadFrequently:true});
 const atlas=afpDrawAtlasUnit;afpDrawAtlasUnit=function(u,...args){
  if(u!==a)return atlas(u,...args);tracking=true;
  try{sp=atlas(u,...args);return sp;}finally{tracking=false;}
 };
 const di=ctx.drawImage.bind(ctx);ctx.drawImage=function(im,...z){if(tracking){const m=ctx.getTransform();ops.push([im,z,[m.a,m.b,m.c,m.d,m.e,m.f],ctx.globalAlpha]);}return di(im,...z);};
 const combat=af264CombatEvent;af264CombatEvent=function(k,u,v,...z){if(k==='damaged'&&v===a&&u===b)log.push(['hit',z[0],z[1]]);return combat(k,u,v,...z);};
 function bounds(){
  const v=a._vis;if(!v||!ops.length)return null;
  const ox=Math.round(v.x*DPR)-115,oy=Math.round(v.y*DPR)-162;
  g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,230,222);
  for(const [im,z,t,alpha] of ops){g.setTransform(t[0],t[1],t[2],t[3],t[4]-ox,t[5]-oy);g.globalAlpha=alpha;g.drawImage(im,...z);}
  g.setTransform(1,0,0,1,0,0);const data=g.getImageData(0,0,230,222).data;
  let sky=222,ground=-1,left=230,right=-1,n=0,m=0,ct=222,cb=-1,cl=230,cr=-1;
  for(let y=0;y<222;y++)for(let x=0;x<230;x++)if(data[4*(230*y+x)+3]>=96){n++;sky=Math.min(sky,y);ground=Math.max(ground,y);left=Math.min(left,x);right=Math.max(right,x);
   if(Math.abs((x+ox)/DPR-v.x)<v.px*.19){m++;ct=Math.min(ct,y);cb=Math.max(cb,y);cl=Math.min(cl,x);cr=Math.max(cr,x);}
  }
  if(!n)return null;
  const crop=[(left+ox)/DPR,(sky+oy)/DPR,(right+1+ox)/DPR,(ground+1+oy)/DPR];
  return {crop,h:crop[3]-crop[1],w:crop[2]-crop[0],coreH:(cb+1-ct)/DPR,coreW:(cr+1-cl)/DPR,peripheralAlphaPx:n-m,bodyAlphaPx:n,footGap:crop[3]-v.y,groundDelta:v.y-laneY(a.lane,laneX(a.x)),ops:ops.map(o=>o[1].slice(0,4)),dst:ops.map(o=>[o[1][6],o[1][7],Math.abs(o[2][0])/DPR,Math.abs(o[2][3])/DPR,o[0].width,o[0].height]),px:v.px};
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
   a=make('afn_alize_bicakli',team,lane,.50-dir*.19,701);b=make('af37_agir_zirhli',opp,lane,.50+dir*.043,702);
   a._af285R=11.95;b.cd=1e6;b.speed=0;baseSpeed=a.speed;a.speed=0;counter=0;
   units=[a];draw(0);stop();
 },
 readyPair(){ops=[];draw(0);return !!sp&&ops.length>0;},
 sample(){return {ts:elapsed,ax:a.x,bx:b.x,phase:a._af285S||0,hits:a._afHits||0,hp:a.hp,enemyHp:b.hp,walk:a.animMove||0,log:log.slice(),bounds:bounds(),portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null};},
 step(){ops=[];log=[];if(counter++===8){a.speed=baseSpeed;units.push(b);}stop();enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();return this.sample()},
 shot(){return document.querySelector('canvas').toDataURL('image/webp',.81)}
 };
})();
