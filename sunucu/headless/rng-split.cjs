'use strict';
// Referee environment shared by Chromium and the Node VM (Playwright addInitScript in both hosts).
// Root cause of the Chromium vs VM mechanical drift (13.12.2026, sites listed in RNG-KOK-NEDEN.md):
// combat and cosmetics drew from one Math.random stream, and the cosmetic draws depended on the
// environment: the sound gate af222Ok (wall clock + Math.random), Web Audio synthesis (Chromium only),
// particle burst() (graphics setting, render loop), boot-time UI scripts that fail in the VM, and
// timers that fire between steps only in Chromium. Each extra draw shifted every later combat roll.
// Here combat rolls come from their own seeded stream, only inside the referee API calls and never
// below a cosmetic function; everything else uses a second stream. Clocks follow referee steps
// (100 ms each, counted at the API), never the wall clock; audio is off. Rules and the game file are unchanged.
function refereeInit(seed){
 localStorage.setItem('afpFtueOffV1','1');
 const EPOCH=1765600000000;
 const lcg=s=>()=>((s=Math.imul(1664525,s)+1013904223>>>0)/4294967296);
 const combat=lcg(seed>>>0),cosmetic=lcg((seed^0x5bd1e995)>>>0);
 const COSMETIC=new Set(['af222Ok','af222Snd','af222AttackSound','af222HitSound','burst','af274Beep']);
 // The game's tick state lives inside a closure, so time is counted here: step k runs at k*100 ms.
 let depth=0,steps=0,now=0;
 const simNow=()=>now;
 const D=Date;
 window.Date=class extends D{constructor(...a){a.length?super(...a):super(EPOCH+simNow())}static now(){return EPOCH+simNow()}};
 performance.now=()=>simNow();
 for(const k of ['AudioContext','webkitAudioContext','OfflineAudioContext'])try{delete window[k];window[k]=undefined}catch(_){}
 function cosmeticCaller(){
  const prep=Error.prepareStackTrace,limit=Error.stackTraceLimit,o={};
  Error.prepareStackTrace=(_,cs)=>cs;Error.stackTraceLimit=24;
  try{Error.captureStackTrace(o,random);for(const c of o.stack)if(COSMETIC.has(c.getFunctionName()))return true;return false}
  finally{Error.prepareStackTrace=prep;Error.stackTraceLimit=limit}
 }
 function random(){return depth>0&&!cosmeticCaller()?combat():cosmetic()}
 Math.random=random;
 const enter=(f,self,args)=>{depth++;try{return f.apply(self,args)}finally{depth--}};
 const wrapApi=api=>{
  if(!api||typeof api!=='object')return api;
  for(const k of Object.keys(api))if(typeof api[k]==='function'){
   const f=api[k];
   api[k]=k==='advance'?function(n){
    const count=Number.isSafeInteger(n)&&n>0?n:0;
    now=(steps+(count?1:0))*100;
    try{return enter(f,this,[n])}finally{steps+=count;now=steps*100}
   }:function(...a){return enter(f,this,a)};
  }
  return api;
 };
 for(const name of ['afpFourSeat','afpDuel']){
  let value;
  Object.defineProperty(window,name,{configurable:true,enumerable:true,get:()=>value,
   set:v=>{value=typeof v==='function'?function(...a){return wrapApi(enter(v,this,a))}:v}});
 }
}
// The legacy single stream (AFP_RNG_SPLIT=0) stays available for rollback.
function legacyInit(seed){
 localStorage.setItem('afpFtueOffV1','1');
 let state=seed;
 Math.random=()=>((state=Math.imul(1664525,state)+1013904223>>>0)/4294967296);
}
const split=env=>env.AFP_RNG_SPLIT!=='0';
// A journal is replayed only by the same engine and the same randomness rule that wrote it.
const engineId=(pin,env,vm)=>pin+(vm?':vm-sim':'')+(split(env)?':rng2':'');
module.exports={refereeInit,legacyInit,initFor:env=>split(env)?refereeInit:legacyInit,engineId};
