'use strict';
// Claude · VM ↔ Chromium referee equivalence (R1.2 §12.7 DESYNC-FINGERPRINT). QA only, no runtime use.
// Same pinned referee (35ebb6a9), same shims, same sim clock, Math.random reseeded right before the match,
// same command script; per-step digest of advance() stats + every seat's view; reports the first divergence.
// AFP_EQ_ENGINES=vc (default) | vv | cc compares VM/Chromium against each other or themselves.
// usage: CHROMIUM=… node sunucu/headless/equiv.cjs referee.html four|arena SEED [STEPS]
const crypto=require('crypto'),vm=require('vm'),fs=require('fs'),http=require('http');
const {load}=require('./vm-referee.cjs');
const {compile}=require('../duel/referee.cjs');
const [file,MODE='four',seedArg='4321',stepsArg='90']=process.argv.slice(2);
const seed=+seedArg,STEPS=+stepsArg,id='equiv327',seats=MODE==='arena'?2:4;
const ANCHOR='window.AFPOnlineBattleInternal={';
const SHIM='window.__afpSimNow=()=>last;';
const CLOCK=`(()=>{const B=1765600000000,D=Date,now=()=>B+(typeof window.__afpSimNow==='function'?window.__afpSimNow():0);
 globalThis.Date=class extends D{constructor(...a){a.length?super(...a):super(now())}static now(){return now()}};
 performance.now=()=>now()-B;})()`;
const RESEED=s=>`Math.random=(()=>{let s=${s>>>0};return()=>(s=Math.imul(1664525,s)+1013904223>>>0)/4294967296})();`;
const START=MODE==='arena'?`window.__eq=afpDuel(true,'${id}',${seed},undefined,'arena');__eq.start();`:`window.__eq=afpFourSeat(true,'${id}',${seed});__eq.start();`;
const cmd=(i,cardId,seq)=>{const left=i<=(MODE==='arena'?1:2);
 return MODE==='arena'?{cardId,lane:1,x:i===1?.35:1-.35,side:i===1?'ally':'enemy'}:{type:'play',matchId:id,seq,cardId,lane:1,x:left?.35:.65,side:left?'ally':'enemy'};};
const strip=v=>JSON.stringify(v,(k,x)=>k==='snapshotSeq'?undefined:x);
async function drive(api){
 const out=[],seq=[0,0,0,0,0];
 for(let s=0;s<STEPS;s++){
  const stats=await api.advance(20);const h=crypto.createHash('sha256').update(JSON.stringify(stats));
  for(let i=1;i<=seats;i++){const v=await api.view(i);h.update(strip(v));
   if(!stats.verdict)for(const cardId of v.own.hand){if(await api.play(i,cmd(i,cardId,seq[i]+1))){seq[i]++;break}}}
  out.push({d:h.digest('hex').slice(0,16),elapsed:stats.elapsed,verdict:stats.verdict||null});
  if(s<+(process.env.AFP_EQ_DUMP||0))(drive.dump=drive.dump||[]).push({s,stats,views:await Promise.all([1,2,3,4].slice(0,seats).map(i=>api.view(i)))});
  if(stats.verdict)break;
 }
 const dump=drive.dump;drive.dump=null;return {steps:out,seq,dump};
}
async function viaVm(html){
 const r=load(file,{seed:1,shims:SHIM,html});
 vm.runInContext(CLOCK,r.ctx);vm.runInContext(RESEED(seed),r.ctx);vm.runInContext(START,r.ctx);
 const f=r.win.__eq;
 return drive({advance:n=>JSON.parse(JSON.stringify(f.advance(n))),view:i=>JSON.parse(JSON.stringify(f.viewFor(i))),play:(i,c)=>!!f.play(i,c)});
}
async function viaChromium(html){
 const {chromium}=require('playwright');
 if(html.split(ANCHOR).length!==2)throw Error('anchor');
 const src=process.env.AFP_EQ_LEAN?require('../lean327.cjs')(html).toString():html;
 const page=src.replace(ANCHOR,SHIM+'\n'+ANCHOR);
 const server=http.createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(page)});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({executablePath:process.env.CHROMIUM,args:['--disable-gpu','--proxy-server=127.0.0.1:9','--disable-dev-shm-usage']});
 try{
  const p=await b.newPage({viewport:{width:740,height:360}});
  await p.addInitScript(()=>{localStorage.setItem('afpFtueOffV1','1');});
  await p.goto('http://127.0.0.1:'+server.address().port+'/',{timeout:180000});
  await p.evaluate(CLOCK+';'+RESEED(seed)+';'+START);
  return await drive({advance:n=>p.evaluate(n=>window.__eq.advance(n),n),view:i=>p.evaluate(i=>window.__eq.viewFor(i),i),play:(i,c)=>p.evaluate(([i,c])=>!!window.__eq.play(i,c),[i,c])});
 }finally{await b.close();server.close()}
}
(async()=>{
 const html=MODE==='arena'?compile(file):fs.readFileSync(file,'utf8');
 const E=process.env.AFP_EQ_ENGINES||'vc',run=e=>e==='v'?viaVm(html):viaChromium(html);
 const a=await run(E[0]),b=await run(E[1]);
 let first=-1;const n=Math.max(a.steps.length,b.steps.length);
 for(let i=0;i<n;i++)if(a.steps[i]?.d!==b.steps[i]?.d){first=i;break}
 if(process.env.AFP_EQ_DUMP)require('fs').writeFileSync(process.env.AFP_EQ_DUMPFILE||'/dev/stderr',JSON.stringify({a:a.dump,b:b.dump}));
 console.log(JSON.stringify({mode:MODE,seed,steps:[a.steps.length,b.steps.length],engines:E,seq:{a:a.seq,b:b.seq},
  verdict:{a:a.steps.at(-1).verdict,b:b.steps.at(-1).verdict},firstDivergence:first,
  at:first<0?null:{a:a.steps[first],b:b.steps[first]}}));
})().catch(e=>{console.error(e);process.exit(1)});
