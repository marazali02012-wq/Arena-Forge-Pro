/* Controlled combined lanes in one actual offline Arena engine battle. */
window.qaSharedFX=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 let u=[], flags=[], flashDepth=0, cut=false;
 const gold=AF285_VFX.gold_burst;
 AF285_VFX.gold_burst=function(f,p){flashDepth++;try{return gold(f,p)}finally{flashDepth--}};
 const glow=af327Glow;
 af327Glow=function(x,y,r,c,a){if(flashDepth)flags.push(['gold',x,y,r,a]);return glow(x,y,r,c,a)};
 window.qaSameFX=(k,id,d)=>flags.push([k,id,d]);
 function make(id,team,lane,x,uid,opts={}){
  const s=heroStats(id),d=team==='ally'?1:-1;const h=opts.hp??3000;
  return {uid,heroType:id,team,lane,x,level:s.level,hp:h,maxHp:3000,atk:opts.atk??s.atk,cd:opts.cd??99,
  attackPeriod:s.period,isRoster:true,speed:opts.move?d*Math.abs(s.speed||.052):0,power:s.power,mass:s.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:d,_af285R:opts.ready??9999};
 }
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
    try{startGame('arena')}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false}
    stop();window.__AF321_FORCE_2D=true;af321Mode='2d';AFNewMinions.preload('afn_zincir_kiran',true);AFNewMinions.preload('afn_kirik_kuklaci',true);
  },
  ready(){draw(0);stop();return window.__AFPBattleSceneArtReady===true;},
  setup(team){
   stop();elapsed=10;last=performance.now();lastPresentedFrame=last;
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   af330SeedRng(0x316);let seed=813;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   const d=team==='ally'?1:-1, enemy=team==='ally'?'enemy':'ally';
   u=[
    make('afn_zincir_kiran',team,0,.5-d*.11,701,{ready:10.20}),
    make('af37_kilicli_asker',enemy,0,.5+d*.11,702),
    make('afn_kirik_kuklaci',team,1,.5-d*.11,703,{ready:10.20}),
    make('af37_kilicli_asker',enemy,1,.5+d*.11,704),
    make('af37_agir_zirhli',team,2,.50-d*.085,705,{hp:1450,cd:.20,move:true}),
    make('af37_kilicli_asker',enemy,2,.50+d*.088,706,{cd:.20,move:true}),
    make('af37_altin_muhafiz',team,2,.50-d*.16,707,{ready:10.15,atk:0,move:true})
   ];units=u.slice();cut=false;flags=[];draw(0);stop();
  },
  step(scene){
   stop();
   if(scene==='cut'&&!cut&&u[2]._af285S===AF285_CAST&&elapsed-u[2]._af285A>.06){
    if(!af285Stun(u[3],u[2],1.4))throw Error('A09 scripted stun rejected');cut=true;
   }
   flags=[];enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+25);stop();
   const read=z=>[z.uid,z.hp,z.x,z.lane,z._af285S||0,z._afHits||0,z.absorb||0,z.absorbUntil||0,z._af285DragEnd||0,z.stunUntil||0];
   return {t:elapsed,mechanics:u.map(read),portal:[allySharedHP,enemySharedHP],rng:af330State,marks:flags.slice(),cut,err:window.__afLastDrawError||null};
  },
  shot(){return canvas.toDataURL('image/webp',.83)}
 };
})();