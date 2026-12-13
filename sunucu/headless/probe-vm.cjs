'use strict';
// Same command script as qa/free327/probe.cjs (four mode), driven in a Node VM instead of Chromium.
// AFP_CLOCK_SKEW perturbs Date.now/performance.now to detect wall-clock dependence in the sim.
const crypto=require('crypto'),vm=require('vm');
const {load}=require('./vm-referee.cjs');
const file=process.argv[2],seed=+(process.argv[3]||4321),skew=+(process.env.AFP_CLOCK_SKEW||0);
const SIM=process.env.AFP_CLOCK==='sim';
// sim clock: the referee closure exposes its own tick time, so throttles see 100 ms per step like a steady client.
const shims=(process.env.AFP_SHIM_FILL?'if(typeof af36FillAllyHand==="undefined")var af36FillAllyHand=function(){};':'')+(SIM?'window.__afpSimNow=()=>last;':'');
const MODE=process.env.AFP_MODE||'four';
const lean=s=>require('../lean327.cjs')(s).toString();
const packed=/\.engine\.json$/.test(file);
const raw=MODE==='arena'&&!packed?require('../duel/referee.cjs').compile(file):undefined;
const html=packed?undefined:process.env.AFP_LEAN?lean(raw??require('fs').readFileSync(file)):raw;
if(html)console.error('input sha256',crypto.createHash('sha256').update(html).digest('hex'));
const r=load(file,{seed,shims,html});
let clock=1765600000000;
vm.runInContext(`(()=>{const D=Date;const now=()=>__clock();
 globalThis.Date=class extends D{constructor(...a){a.length?super(...a):super(now())}static now(){return now()}};
 performance.now=()=>now()-1765600000000;})()`,Object.assign(r.ctx,{__clock:SIM?()=>1765600000000+r.win.__afpSimNow():()=>clock+=skew}));
const w=r.win;
w.localStorage.setItem('afpFtueOffV1','1');
const id='memory327';
const seats=MODE==='arena'?2:4;
const f=MODE==='arena'?w.afpDuel(true,id,seed,undefined,'arena'):w.afpFourSeat(true,id,seed);f.start();
const hash=crypto.createHash('sha256'),seq=[0,0,0,0,0];
let stats;const t0=process.hrtime.bigint();
for(let tick=0;tick<1800;tick+=20){
 stats=f.advance(20);
 hash.update(JSON.stringify(stats));
 for(let i=1;i<=seats;i++){
  const v=JSON.parse(JSON.stringify(f.viewFor(i)));
  hash.update(JSON.stringify(v,(k,v)=>k==='snapshotSeq'?undefined:v));
  if(!stats.verdict)for(const cardId of v.own.hand){
   const left=i<=(MODE==='arena'?1:2);
   // arena: openDuel mirrors seat 2's x; four: probe passes the mirrored x directly.
   const cmd=MODE==='arena'?{cardId,lane:1,x:i===1?.35:1-.35,side:i===1?'ally':'enemy'}:{type:'play',matchId:id,seq:seq[i]+1,cardId,lane:1,x:left?.35:.65,side:left?'ally':'enemy'};
   if(f.play(i,cmd)){seq[i]++;break}
  }
 }
 if(stats.verdict)break;
}
const mem=process.memoryUsage();
console.log(JSON.stringify({mode:MODE,engine:'vm',clock:SIM?'sim':'skew',seed,skew,seq,verdict:stats.verdict,elapsed:stats.elapsed,
 digest:hash.digest('hex'),bootErrors:r.errors.length,simMs:Number(process.hrtime.bigint()-t0)/1e6,
 rssMiB:+(mem.rss/2**20).toFixed(1),heapMiB:+(mem.heapUsed/2**20).toFixed(1)}));
