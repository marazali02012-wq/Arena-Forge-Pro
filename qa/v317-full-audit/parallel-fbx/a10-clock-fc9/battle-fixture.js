window.qaClock=(()=>{
 const ID='afn_kirik_saat_efendisi';
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let u, companions, marks=[], fields=[], hands=[], overlays=[], mutationAt=null;
 const unit=(id,team,lane,x,uid)=>{
   const s=heroStats(id);
   return {uid,heroType:id,team,lane,x,level:s.level,hp:3000,maxHp:3000,atk:s.atk,cd:99,attackPeriod:s.period,isRoster:true,speed:0,power:s.power,mass:s.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:team==='ally'?1:-1,_af285R:9999};
 };
 window.qaClockTarget=(u, mark, stun)=>marks.push({uid:u.uid,lane:u.lane,x:u.x,at:mark.t,until:mark.until,kind:stun?'stun':'slow'});
 window.qaClockOverlay=(f,p)=>overlays.push({lane:f.lane,x:f.x0,age:elapsed-f.t0,progress:p});
 window.qaClockField=(f,p)=>fields.push({lane:f.lane,x:f.x0,life:f.life,age:elapsed-f.t0,progress:p});
 window.qaClockHand=(u,i,x,y)=>hands.push({uid:u.uid,lane:u.lane,key:i,x,y});
 return {
   start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
    try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
    stop();window.__AF321_FORCE_2D=true;af321Mode='2d';window.AFNewMinions.preload(ID,true);
   },
   ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
   setup(team,lane,kind){
    stop();elapsed=10;last=performance.now();lastPresentedFrame=last;
    af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
    if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
    af330State=0x316;let seed=813;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
    const dir=team==='ally'?1:-1, enemy=team==='ally'?'enemy':'ally';
    u=unit(ID,team,lane,.5-dir*.115,701);
    const mk=(uid,d,q=enemy,l=lane)=>unit('af37_kilicli_asker',q,l,u.x+d*dir,uid);
    companions=[mk(702,.16),mk(703,.225),mk(704,.16,team),mk(705,.20,enemy,(lane+1)%3),mk(706,.28)];
    u._af285R=10.20;units=[u,...companions];mutationAt=null;draw(0);stop();
   },
   step(scenario){
    stop();
    const v=companions[0];
    if(mutationAt===null){
     const pre=u._af285S===AF285_CAST&&(elapsed-u._af285A)>.065;
     const post=afM55Marks.has(v)&&elapsed-afM55Marks.get(v).t>=0;
     if(pre&&scenario==='pre-depart'||post&&scenario==='post-depart'){v.lane=(u.lane+1)%3;mutationAt=elapsed;}
     if(pre&&scenario==='immune'||post&&scenario==='post-immune'){v.immuneUntil=20;mutationAt=elapsed;}
    }
    marks=[];fields=[];hands=[];overlays=[];enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+25);stop();
    return {t:elapsed,marks,fields,hands,overlays,mutationAt,caster:[u.uid,u.hp,u.lane,u.x],phase:u._af285S||0,
     actualFields:AF285_CLOCKS.map(f=>[f.lane,f.x,f.until,f.next]),targets:companions.map(v=>({uid:v.uid,lane:v.lane,x:v.x,hp:v.hp,immune:v.immuneUntil||0,slow:v.slowUntil||0,stun:v.stunUntil||0,tempo:v.tslow||0,ttl:v.tslowUntil||0,receipt:afM55Marks.get(v)?.t??null})),portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null};
   },
   jpg(){return document.querySelector('canvas').toDataURL('image/webp',.86);}
 };
})();
