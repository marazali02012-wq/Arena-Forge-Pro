(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const make=(type,team,dx)=>{const s=heroStats(type);return {uid:dx<0?601:602,team,lane:1,x:.5+dx,hp:500,maxHp:500,speed:0,
  mass:s.mass,power:s.power,atk:100,cd:999,attackPeriod:s.period||.9,phase:0,heroType:type,level:s.level,isHero:false,isRoster:true,
  spawnedAt:elapsed,showLabelUntil:0,facingDir:dx<0?1:-1,dots:{},_af285R:Infinity};};
 window.__QH={
  begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();return playing;},
  ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
  hit(targetType,kind,team,lane=1){
   stop();window.__AF321_FORCE_2D=true;af321Mode='2d';
   elapsed=10;last=performance.now();lastPresentedFrame=last;af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   const dir=team==='ally'?1:-1, t=make(targetType,team,dir*.009),s=make('af37_cuce_savasci',team==='ally'?'enemy':'ally',-dir*.009);
   t.lane=s.lane=lane;
   if(kind==='dodge'){t.dodgeUntil=11;t.dodgeBuff=1;}
   if(kind==='immune')t.immuneUntil=11;
   if(kind==='absorb'){t.absorb=180;t.absorbUntil=11;}
   if(kind==='partial'){t.absorb=12;t.absorbUntil=11;}
   if(kind==='prior'){t.absorb=180;t.absorbUntil=11;t.hitFlash=.061;}
   units=[s,t];draw(0);
   const hp=t.hp,shield=t.absorb||0;
   af323ApplyHit(s,t,80);
   draw(0);elapsed+=.032;draw(0);
   return {kind,target:targetType,team,lane,hpBefore:hp,hpAfter:t.hp,shieldDelta:shield-(t.absorb||0),fx:t.hitFlash||0,rigHurt:t._af321?.hurt??null,visible:!!t._vis,
    errors:window.__afLastDrawError||null,killed:t.killedBy||null,damageEvents:combatTexts.filter(x=>/^-[0-9]/.test(String(x.t||x.text||''))).length};
  }
 };
})();
