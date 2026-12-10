/* Controlled offline fixture. No mutation outside its disposable battle. */
window.qaG01G02=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 let a,b,c,side1,side2,alphaCan=document.createElement('canvas'),alphaCtx=alphaCan.getContext('2d',{willReadFrequently:true}),active=null,draws=[],flags=[],mute=null,seed=0,rngCalls=0,randomSources={};
 const dome=AF285_CUE.dome;AF285_CUE.dome=function(u){const back=active;active=['dome',u.uid,u.hp];try{return dome(u);}finally{active=back;}};
 const gold=AF285_VFX.gold_burst;AF285_VFX.gold_burst=function(f,p){const back=active;active=['gold',p];try{return gold(f,p);}finally{active=back;}};
 const glow=af327Glow;af327Glow=function(x,y,r,c,a){if(active?.[0]==='gold')flags.push({phase:active[1],x,y,r,alpha:a});return glow(x,y,r,c,a);};
 const power=AFX.power;AFX.power=function(f,t){const back=active;active=['power',f.card,f.stage,elapsed-f.t0];try{return power(f,t);}finally{active=back;}};
 const img=ctx.drawImage.bind(ctx);ctx.drawImage=function(im,...z){if(active&&(active[0]==='dome'||active[1]==='af37_agir_zirhli')){const m=ctx.getTransform();if(active[0]==='dome'&&z.length===8){alphaCtx.globalAlpha=ctx.globalAlpha;alphaCtx.drawImage(im,...z);}
 draws.push({active:active.slice(),a:ctx.globalAlpha,z:z.slice(),t:[m.a,m.d,m.e,m.f]});if(mute==='all'||mute===active[0])return;}return img(im,...z);};
 function hp(u){return [u.hp,u.absorb||0,u.absorbUntil||0,u._af285S||0,u._afHits||0,u.stunUntil||0,u.x,u.dr||0,u.drUntil||0,u._af285Dome||0];}
 function head(u){const s=u._af321, K=s?.K,M=s?.M,V=s?.V;if(!(K&&M&&V))return null;return AF321.bonePoint(K,M,AF321.BONES.HEAD,K.rig.head?.[0]??K.anchor[0],K.rig.head?.[1]??K.anchor[1]-K.Hs*.78,V);}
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
 setup(team,lane,s,variant){
   stop();elapsed=10;last=performance.now();lastPresentedFrame=last;
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   af330SeedRng(s);seed=s;rngCalls=0;randomSources={};Math.random=()=>{rngCalls++;const raw=(Error().stack||'').split('\n')[2]||'';const k=raw.trim().split(' (')[0].replace(/:\d+:\d+$/, '');randomSources[k]=(randomSources[k]||0)+1;seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
   const dir=team==='ally'?1:-1,opp=team==='ally'?'enemy':'ally';
   a=make('af37_agir_zirhli',team,lane,.50-dir*.085,701);
   b=make('af37_kilicli_asker',opp,lane,.50+dir*.088,702);
   c=make('af37_altin_muhafiz',team,lane,.50-dir*.16,703);
   a.hp=1450;side1=make('af37_kilicli_asker',team,lane,.50-dir*.025,704);side2=make('af37_kalkanli_savasci',team,lane,.50-dir*.124,705);
  for(const q of [a,c,side1,side2]){q.speed=0;q.cd=1e6;q.atk=0;q._af285R=1e6;}
  b.atk=190;b.attackPeriod=.7;alphaCan.width=W;alphaCan.height=H;
   c._af285R=10.15; c.cd=1e6; c.atk=0;
   if(variant==='lethal'){a.cd=1e6;a.atk=0;}
   if(variant==='single'){c.x=a.x-dir*.13;units=[a,b,c];}else if(variant==='blue'){const p=make('afn_ayaz_kalkanlisi',team,lane,a.x,701);p.cd=1e6;p.speed=0;p._af285R=10.15;b.atk=150; a=p;units=[a,b];}else units=[a,b,c,side1,side2];mute=variant==='muted'?'dome':null;
   draw(0);stop();
 },
 imagesReady(){return !!af285DomeImg(1)&&!!af285DomeImg(2);},
 readyPair(){draw(0);return !!a?._vis&&!!b?._vis;},
 sample(){return {ts:elapsed,gold:flags.slice(),draws:draws.slice(),state:[hp(a),hp(b),hp(c),hp(side1),hp(side2)],overlay:[a,side1,side2].map(u=>{const v=u._vis;if(!v)return null;const buf=alphaCtx.getImageData(Math.round(v.x-5),Math.round(v.y-v.px*.65),10,16).data;let max=0,sum=0,h=0;for(let i=3;i<buf.length;i+=4){max=Math.max(buf[i],max);sum+=buf[i];if(buf[i]>140)h++;}return {max,mean:sum/(buf.length/4),high:h};}),head:head(a),fallen:fallenUnits.map(f=>[f.heroType,!!f.grave]),gameRng:af330State,mathRng:seed,rngCalls,randomSources:{...randomSources},a:sample(a),b:sample(b),portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null}},
 step(){flags=[];draws=[];alphaCtx.clearRect(0,0,W,H);stop();enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();return this.sample()},
 shot(){return document.querySelector('canvas').toDataURL('image/webp',.81)}
 };
})();