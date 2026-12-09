window.qaBulk=(()=>{
 function unit(type,team,id){
  const st=heroStats(type);
  return {uid:id,heroType:type,team,lane:1,x:team==='ally'?.41:.59,facingDir:team==='ally'?1:-1,level:st.level,
   hp:3000,maxHp:3000,atk:st.atk,cd:.25,attackPeriod:st.period,isRoster:true,speed:0,power:st.power,mass:st.mass,dots:{},showLabelUntil:0,spawnedAt:-20};
 }
 function stop(){if(af316Raf)cancelAnimationFrame(af316Raf);}
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();
   window.__AF321_FORCE_2D=true;af321Mode='2d';},
  ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
  roster(){return AF59_SELECTED_IDS.slice();},
  warm(ids){for(const id of ids){
   if(AFNewMinions.has(id))AFNewMinions.preload(id,true);
   const r=af320Resolve(unit(id,'ally',701));AF321.get(r.kind);
  }},
  drawCase(id,team,mode,p){
   stop();af285ResetBattleEffects();AFX.clear();elapsed=10;const u=unit(id,team,701);units=[u];u._afEng=1;
   if(mode==='normal'){u._af290WindAt=9.8;u._af290WindEnd=10.2;elapsed=9.8+.40*p;}
   else if(mode==='release'){u._afHits=1;u._afHitAt=10;elapsed=10+.12*p;}
   else if(['special','cast','dead','ghost','captured','stunned','lane'].includes(mode)){u._af285S=mode==='cast'?2:1;u._af285C={lane:1,data:{}};u._af285A=9.8;u._af285B=10.2;u._af285R=99;elapsed=9.8+.40*p;}
   
   if(mode==='dead')u.hp=0;
   if(mode==='ghost')u._afBattleGhost=true;
   if(mode==='captured')u._afp177CaptiveBy=999;
   if(mode==='lane')u.lane=2;
   if(mode==='stunned')u.stunUntil=12;
   draw(0);stop();
   const P=u._af321?.P,V=u._af321?.V,K=u._af321?.K,r=u._vis,canvas2=document.querySelector('canvas');
   return {arch:!!(P?.m03Grip||P?.bulkGrip||u.__qaBulkAtlas),paint:u.__qaPackProp??null,custom:AFNewMinions.has(id),mesh:K?.name||null,
    x:r?.x??null,y:r?.y??null,top:r?.top??null,clip:P?.bulkGrip||null,atlas:u.__qaBulkAtlas??null,error:window.__afLastDrawError||null};
  },
  real(id,team){
   stop();elapsed=10;last=performance.now();lastPresentedFrame=last;enemyClock=eventClock=0;
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   let seed=813;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   const u=unit(id,team,701),v=unit(id==='afn_sedef_pervane'?'af37_orman_okcu':'af37_agir_zirhli',team==='ally'?'enemy':'ally',702);
   const dir=team==='ally'?1:-1;u.x=.5-dir*.045;v.x=.5+dir*.035;u.speed=dir*.055;v.speed=0;v.cd=id==='afn_sedef_pervane'?1:99;
   const covered=id==='afn_mantar_davulcusu'?unit('af37_agir_zirhli',team,703):null;
   if(covered){covered.x=u.x-dir*.03;covered.speed=0;covered.cd=99;}
   units=covered?[u,v,covered]:[u,v];draw(0);
   const rows=[];for(let i=0;i<100;i++){
    stop();u.__qaBulkAtlas=null;u.__qaBulkArm=false;u.__qaPackProp=null;enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();
    rows.push({h:v.hp,self:u.hp,x:u.x,vx:v.x,hit:u._afHits||0,phase:u._af285S||0,tempo:covered?[covered._af267Tempo||0,covered._af267TempoUntil||0]:null,fan:[u._af285FanUntil||0,u._af285FanReady||0],paint:u.__qaPackProp??null,error:window.__afLastDrawError||null});
   }
   return rows;
  }
 };
})();
