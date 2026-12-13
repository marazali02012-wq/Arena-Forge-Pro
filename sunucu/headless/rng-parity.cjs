'use strict';
// QA only: Chromium vs Node VM on the production host path with headless/rng-split.cjs.
// Both engines get the same init script, the same referee build and the same command tape;
// prints the first step whose digest (advance() stats + every seat's view) differs.
// usage: CHROMIUM=/path/chrome AFP_PARITY_ENGINES=vc|vv|cc node rng-parity.cjs referee.html four|arena [SEED] [STEPS]
// The VM side needs AFP_FOUR_PACK / AFP_DUEL_PACK (packs of the same referee.html).
const crypto=require('node:crypto'),http=require('node:http'),fs=require('node:fs');
const vmh=require('./browser.cjs'),{refereeInit,legacyInit}=require('./rng-split.cjs');
const PIN='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b';
const [file,MODE='four',seedArg='4321',stepsArg='1200']=process.argv.slice(2);
const SEED=+seedArg,STEPS=+stepsArg,seats=MODE==='arena'?2:4,init=process.env.AFP_RNG_SPLIT==='0'?legacyInit:refereeInit;
async function drive(page){
 await page.addInitScript(init,SEED);
 await page.goto(page.url0??'about:blank');
 await page.evaluate(([mode,seed])=>{window.__r=mode==='arena'?afpDuel(true,'parity',seed,undefined,'arena'):afpFourSeat(true,'parity',seed);__r.start()},[MODE,SEED]);
 const steps=[];
 for(let t=0;t<STEPS;t++){
  const out=await page.evaluate(([seats,mode,t])=>{
   const st=__r.advance(1),views=[];
   for(let i=1;i<=seats;i++){
    const v=JSON.parse(JSON.stringify(__r.viewFor(i)));views.push(v);
    if(!st.verdict&&t%7===i)for(const cardId of v.own.hand){
     const left=i<=(mode==='arena'?1:2);
     const cmd=mode==='arena'?{cardId,lane:t%3,x:i===1?.35:.65,side:i===1?'ally':'enemy'}:{type:'play',matchId:'parity',seq:0,cardId,lane:t%3,x:left?.35:.65,side:left?'ally':'enemy'};
     if(__r.play(i,cmd)){v.played=cardId;break}
    }
   }
   return {st,views};
  },[seats,MODE,t]);
  steps.push({d:crypto.createHash('sha256').update(JSON.stringify(out,(k,v)=>k==='snapshotSeq'?undefined:v)).digest('hex').slice(0,16),elapsed:out.st.elapsed,verdict:out.st.verdict??null});
  if(out.st.verdict)break;
 }
 return steps;
}
async function vmRun(){
 const pack=vmh.readPack(MODE==='arena'?process.env.AFP_DUEL_PACK:process.env.AFP_FOUR_PACK,PIN);
 const b=await vmh.chromium(pack).launch();try{return await drive(await b.newPage())}finally{await b.close()}
}
async function chromeRun(){
 const html=MODE==='arena'?require('../duel/referee.cjs').compile(file):fs.readFileSync(file,'utf8');
 if(crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex')!==PIN)throw Error('wrong referee build');
 const server=http.createServer((q,r)=>{if(q.url!=='/'){r.writeHead(404);r.end();return}r.setHeader('Content-Type','text/html; charset=utf-8');r.end(html)});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await require('playwright').chromium.launch({executablePath:process.env.CHROMIUM,args:['--disable-gpu','--proxy-server=127.0.0.1:9','--disable-dev-shm-usage']});
 try{
  const page=await b.newPage({viewport:{width:740,height:360}});
  page.url0='http://127.0.0.1:'+server.address().port+'/';
  const goto=page.goto.bind(page);page.goto=u=>goto(u,{timeout:180000});
  return await drive(page);
 }finally{await b.close();server.close()}
}
(async()=>{
 const E=process.env.AFP_PARITY_ENGINES||'vc',run=e=>e==='v'?vmRun():chromeRun();
 const a=await run(E[0]),b=await run(E[1]);
 let first=-1;for(let i=0;i<Math.max(a.length,b.length);i++)if(a[i]?.d!==b[i]?.d){first=i;break}
 console.log(JSON.stringify({mode:MODE,seed:SEED,engines:E,split:init===refereeInit,steps:[a.length,b.length],
  verdict:{a:a.at(-1).verdict,b:b.at(-1).verdict},firstDivergence:first,at:first<0?null:{a:a[first],b:b[first]}}));
 process.exitCode=first<0?0:1;
})().catch(e=>{console.error(e);process.exit(2)});
