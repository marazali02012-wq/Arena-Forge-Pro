window.qaShieldGrip=(()=>{
 const ID='af37_iskelet_kalkanli';
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let self,front,ally,off,scene,d,samples=[],calls=[],damage=[];
 const snap=u=>({uid:u.uid,hp:u.hp,hits:u._afHits||0,absorb:u.absorb||0,until:u.absorbUntil||0,lane:u.lane,x:u.x,team:u.team});
 window.qaShieldGripRender=(u,K,V,P,M,mode)=>{
  if(u!==self)return;
  const at=(j,p)=>{const q=j*6,x=M[q]*p[0]+M[q+2]*p[1]+M[q+4],y=M[q+1]*p[0]+M[q+3]*p[1]+M[q+5];return [V[0]*x+V[2]*y+V[4],V[1]*x+V[3]*y+V[5]];};
  const a=K.rig.hR,b=K.rig.hL;
  samples.push({mode,k:V[3],flip:Math.sign(V[0]),grip:P.bulkGrip?.slice()||null,armR:at(6,a),shieldPivot:at(12,a),armL:at(4,b),swordPivot:at(11,b),shieldEdgeA:at(12,[130,153]),shieldEdgeB:at(12,[184,192]),actualRig:K.name});
 };
 window.qaShieldGripReceipt=(u,a,t)=>{if(u===self)calls.push([elapsed,a,t,u.uid]);};
 function unit(id,uid,team,lane,x){
   const s=heroStats(id);
   return {uid,heroType:id,team,lane,x,level:s.level,hp:1000,maxHp:1000,atk:s.atk,cd:99,attackPeriod:s.period,isRoster:true,speed:0,power:s.power,mass:s.mass,dots:{},spawnedAt:-20,facingDir:team==='ally'?1:-1,_af285R:9999};
 }
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
   stop();window.__AF321_FORCE_2D=true;af321Mode='2d';window.AFNewMinions.preload(ID,true);
  },
  ready(){draw(0);stop();return window.__AFPBattleSceneArtReady===true&&Boolean(af285DomeImg(2));},
  setup(team,lane,kind){
   scene=kind;stop();elapsed=10;last=performance.now();lastPresentedFrame=last;
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   af330State=0x316;let seed=813;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   d=team==='ally'?1:-1;const op=team==='ally'?'enemy':'ally';
   self=unit(ID,741,team,lane,.5);
   front=unit('af37_kilicli_asker',742,op,lane,.5+d*(kind==='normal'?.044:kind==='boundary'?.196:.11));
   ally=unit('af37_kilicli_asker',743,team,lane,.5+d*.15);
   off=unit('af37_kilicli_asker',744,op,(lane+1)%3,.5+d*.11);
   units=[self,front,ally,off];calls=[];damage=[];samples=[];
   if(kind==='normal')self.cd=.08;
   else self._af285R=10.2;
   if(kind==='rear')front.x=.5-d*.11;
   draw(0);stop();
  },
  step(i){
   stop();samples=[];
   if(scene==='cut'&&self._af285S===AF285_WIND&&(self.stunUntil||0)<elapsed)self.stunUntil=elapsed+4;
   if(scene==='depart'&&self._af285S===AF285_WIND)front.lane=(self.lane+2)%3;
   if(scene==='late-depart'&&self._af285S===AF285_CAST)front.lane=(self.lane+2)%3;
   if(scene==='positive'&&calls.length&&damage.length===0){
     const b=snap(self);const dealt=af327DealDamage(self,1,{source:front,team:front.team,key:front.heroType,kind:'spell'});
     damage.push({before:b,after:snap(self),dealt});
   }
   enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+25);stop();
   return {i,t:elapsed,phase:self._af285S||0,winding:self._af290WindEnd>elapsed,players:[self,front,ally,off].map(snap),
    calls:calls.slice(),damage:damage.slice(),samples,portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null};
  },
  jpg(){return document.querySelector('canvas').toDataURL('image/webp',.91);}
 };
})();
