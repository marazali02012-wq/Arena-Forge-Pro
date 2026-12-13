'use strict';
// rng-split.cjs: referee results must not depend on cosmetic randomness or on the environment.
// Each perturbation imitates one way Chromium and the Node VM differ (see RNG-KOK-NEDEN.md).
// Needs the private packs: AFP_FOUR_PACK, AFP_DUEL_PACK (never in a public repository).
const test=require('node:test'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const vmh=require('./browser.cjs'),{refereeInit}=require('./rng-split.cjs');
const PIN='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b';
const STEPS=+(process.env.AFP_RNG_STEPS||400),SEED=4321;
function legacy(seed){localStorage.setItem('afpFtueOffV1','1');Math.random=()=>((seed=Math.imul(1664525,seed)+1013904223>>>0)/4294967296)}
// Chromium runs these between referee steps; the VM drops them. pump() runs them here.
function chromiumScheduling(){
 const raf=new Map(),timeouts=new Map(),intervals=new Map();let id=1e6,clock=0;
 window.requestAnimationFrame=f=>{raf.set(++id,f);return id};window.cancelAnimationFrame=i=>raf.delete(i);
 window.setTimeout=(f,ms,...a)=>{timeouts.set(++id,{f,a,at:clock+(+ms||0)});return id};window.clearTimeout=i=>timeouts.delete(i);
 window.setInterval=(f,ms,...a)=>{intervals.set(++id,{f,a,ms:Math.max(4,+ms||0),at:clock});return id};window.clearInterval=i=>intervals.delete(i);
 window.__pump=()=>{
  clock+=100;
  const run=(f,a=[])=>{try{typeof f==='function'&&f(...a)}catch(_){}};
  for(const [i,f] of [...raf]){raf.delete(i);run(f,[clock])}
  for(const [i,t] of [...timeouts])if(t.at<=clock){timeouts.delete(i);run(t.f,t.a)}
  for(const t of intervals.values())while(t.at+t.ms<=clock){t.at+=t.ms;run(t.f,t.a)}
 };
}
const PERTURB={
 // Timers, the render loop and audio callbacks that only Chromium runs between steps.
 scheduling:{init:chromiumScheduling,between:'__pump()'},
 // Any other draw outside a referee call.
 outside:{between:'for(let i=0;i<37;i++)Math.random()'},
 // Graphics settings change how many particles, and random draws, a hit makes inside a step.
 graphics:{init:()=>localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:true,quality:'low',reduceFx:true}))},
 // Boot scripts that fail in one engine and not the other draw a different number of times.
 boot:{init:()=>{for(let i=0;i<5;i++)Math.random()}},
 // A real wall clock (Chromium without the step clock) reaches the sound gate and every throttle.
 wallclock:{init:()=>{const t0=Date.now;let k=0;performance.now=()=>(k+=7.3)}},
};
async function run(pack,mode,init,perturb){
 const browser=await vmh.chromium(pack).launch(),page=await browser.newPage();
 await page.addInitScript(init,SEED);
 if(perturb?.init)await page.addInitScript(perturb.init);
 await page.goto();
 const seats=mode==='arena'?2:4;
 await page.evaluate(([mode,seed])=>{window.__r=mode==='arena'?afpDuel(true,'rng',seed,undefined,'arena'):afpFourSeat(true,'rng',seed);__r.start()},[mode,SEED]);
 const hash=crypto.createHash('sha256');let last,plays=0;
 for(let t=0;t<STEPS;t++){
  const out=await page.evaluate(([seats,mode,t])=>{
   const st=__r.advance(1),views=[];
   for(let i=1;i<=seats;i++){
    const v=JSON.parse(JSON.stringify(__r.viewFor(i)));views.push(v);
    if(!st.verdict&&t%7===i)for(const cardId of v.own.hand){
     const left=i<=(mode==='arena'?1:2);
     const cmd=mode==='arena'?{cardId,lane:t%3,x:i===1?.35:.65,side:i===1?'ally':'enemy'}:{type:'play',matchId:'rng',seq:0,cardId,lane:t%3,x:left?.35:.65,side:left?'ally':'enemy'};
     if(__r.play(i,cmd)){v.played=cardId;break}
    }
   }
   return {st,views};
  },[seats,mode,t]);
  if(perturb?.between)await page.evaluate(new Function(perturb.between));
  hash.update(JSON.stringify(out,(k,v)=>k==='snapshotSeq'?undefined:v));
  plays+=out.views.filter(v=>v.played).length;last=out.st;
  if(out.st.verdict)break;
 }
 await browser.close();
 return {digest:hash.digest('hex'),plays,elapsed:last.elapsed,verdict:last.verdict};
}
for(const mode of ['four','arena']){
 const file=mode==='four'?process.env.AFP_FOUR_PACK:process.env.AFP_DUEL_PACK;
 test(mode+': combat ignores cosmetic and environment randomness',{skip:!file,timeout:600000},async()=>{
  const pack=vmh.readPack(file,PIN),rows={};
  const base=await run(pack,mode,refereeInit,null);
  assert.equal((await run(pack,mode,refereeInit,null)).digest,base.digest,'not deterministic');
  assert(base.plays>4,'too few accepted plays');
  const oldBase=await run(pack,mode,legacy,null);
  for(const [name,p] of Object.entries(PERTURB)){
   const split=await run(pack,mode,refereeInit,p),old=await run(pack,mode,legacy,p);
   rows[name]={split:split.digest===base.digest,legacy:old.digest===oldBase.digest};
  }
  console.log('['+mode+']',JSON.stringify({digest:base.digest.slice(0,16),plays:base.plays,elapsed:base.elapsed,verdict:base.verdict,unchanged:rows}));
  for(const [name,r] of Object.entries(rows))assert(r.split,name+' changed the match');
 });
}
