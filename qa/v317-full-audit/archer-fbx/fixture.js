
window.qaBodyPreview=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let subject=null,enemy=null, injected=false, counter=0;
 function make(type,team,lane,x,uid){const s=heroStats(type);return {uid,team,lane,x,hp:10000,maxHp:10000,
 speed:0,mass:s.mass,power:s.power,atk:0,cd:100000,attackPeriod:s.period||1,phase:0,heroType:type,level:s.level,isHero:false,
 isRoster:true,spawnedAt:elapsed,showLabelUntil:0,facingDir:team==='ally'?1:-1,dots:{},_af285R:Infinity};}
 return {begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
 try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();if(!playing)throw Error('No engine');},
 ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
 subjectStart(team,lane,simultaneous){
  stop(); injected=false; counter=0; elapsed=10;last=performance.now();lastPresentedFrame=last; enemyClock=0;eventClock=0;
  af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
  window.__AF321_FORCE_2D=true;af321Mode='2d';
  if(!af332B?.ally||!af332B?.enemy)throw Error('Missing commanders');af332B.ally.hero=af332B.enemy.hero='valen';af330State=0x316;let seed=0x316; Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
  const dir=team==='ally'?1:-1;
  subject=make('af37_orman_okcu',team,lane,.5-dir*.23,701);
  subject.atk=heroStats(subject.heroType).atk;subject.cd=.20;subject.speed=dir*.084;subject.attackPeriod=.95;

  enemy=make('af37_agir_zirhli',team==='ally'?'enemy':'ally',lane,.50,702);
  enemy.cd=100;enemy.atk=70;enemy.speed=-dir*.025;
  units=[subject,enemy];draw(0);
 },
 status(){const S=subject._af321,V=S?.V,K=S?.K,M=S?.M,r=subject._vis;
   const feet=K&&M&&V?['L','R'].map((side,i)=>{const pt=K.rig['f'+side],f=AF321.apply(M,AF321.BONES.SH[i]*6,pt[0],pt[1]);return [V[0]*f[0]+V[2]*f[1]+V[4],V[1]*f[0]+V[3]*f[1]+V[5]];}):null;
   return {phase:subject._af285S||0,enemyStun:enemy.stunUntil||0, hitAt:subject._afHitAt??null,counter, andSync:S?.fire||0,
 grip:S?.P?.m03Grip||null, draw:subject.__qaBowDraw===true, y:r?.y??null, spec:af285Fx.filter(f=>f.card===subject.heroType&&f.k==="scout_arrow").slice(-1).map(f=>[f.t||f.t0||null,f.x0,f.x1,f._qaBowOrigin||null]),
 flights:af323Shots.filter(v=>v.u===subject).map(p=>({kind:p.kind,t0:p.t0,t1:p.t1,x0:p.x0,y0:p.y0,age:elapsed-p.t0,target:p.target?.uid,off:[p.ox||0,p.oy||0]})),
 resolved:af323Resolved.filter(v=>v.u===subject).map(p=>({t0:p.t0,t1:p.t1,done:p.resolvedAt,hit:!p.fizzled,lx:p.lx,ly:p.ly,kind:p.kind})),
 muzzle:K&&M&&V?(()=>{const m=AF321.muzzlePoint(K,M,V);return {x:m[0],y:m[1]}})():r?{x:r.muzzleX,y:r.muzzleY}:null,
 enemyHits:enemy._afHits||0,enemyHitAt:enemy._afHitAt??null,enemyHurt:enemy._af321?.hurt||0,attackWeight:S?.wA||0, effects:af285Fx.filter(f=>f.card==='af37_tas_devi').map(f=>[f.k,f.x0,f.lane,f.team,f.a,f.b]),quake:afV310QuakeQueue.map(f=>[f.lane,f.team,f.wave]),t:elapsed,kind:K?.name,fit:K?.mesh?.nv,hp:subject.hp,enemyHp:enemy.hp,x:subject.x,enemyX:enemy.x,facing:subject.facingDir,hits:subject._afHits||0,hurt:S?.hurt||0,walk:S?.wW||0,tau:S?.tau??null,feet,vis:r?{x:r.x,y:r.y,top:r.top,px:r.px}:null,err:window.__afLastDrawError||null};
 },
 warm(){draw(0);return this.status();},
 step(simultaneous){stop();if(simultaneous&&!injected&&af323Shots.some(p=>p.u===subject)){
 const old=subject.hp;af327DealDamage(subject,23,{team:enemy.team,kind:'hit',key:'qa-local'});counter=old-subject.hp;injected=true;
 }enemyClock=0;eventClock=0;enemyEnergy=0;enemyGoldClock=0;tick(last+40);stop();return this.status();},
 delayed(){elapsed+=.16;draw(.16);return this.status();},
 stop(){stop();playing=false;}
 };
})();