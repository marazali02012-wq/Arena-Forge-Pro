'use strict';
const {createHash}=require('node:crypto');
const {readFileSync}=require('node:fs');
// Derive only the private referee closure. Keep both shipped HTML files intact.
function compile(path){
 const html=readFileSync(path,'utf8');
 if(createHash('sha256').update(html).digest('hex')!=='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b')throw Error('wrong referee build');
 const a=html.indexOf('window.afpFourSeat=function('),b=html.indexOf('window.AFPOnlineBattleInternal={',a);
 const src=html.slice(a,b).replace('afpFourSeat=function(referee,matchId,seed,profiles)','afpDuel=function(referee,matchId,seed,profiles,mode)')
  .replace("api.startOnlineBattle('colossus',","api.startOnlineBattle(mode,")
  .replaceAll('i<=4','i<=2').replace('if(i<=2){','if(i===1){')
  .replace('if(opts?.__colossusFinal){','if(true){')
  .replace("verdict??={winner:outcome===null?'draw':outcome?'A':'B'};",`
   const f=af36Run?.flags?.captures;
   verdict??={winnerSeat:outcome===null?0:outcome?1:2,captures:{1:f?.ally||0,2:f?.enemy||0}};`)
  .replace(/     const b=v.colossus;[\s\S]*?\[b.score.enemy,b.score.ally\];/,'');
 return html.slice(0,a)+src+html.slice(b);
}
// The authenticated host owns seat, time and seed. Never evaluate a supplied snapshot.
async function openDuel(browser,html,{mode,seed,id,profiles}){
 if(!['arena','secret','dark','flag'].includes(mode)||!Number.isSafeInteger(seed)||!id)throw Error('invalid duel');
 const page=await browser.newPage({viewport:{width:740,height:360},serviceWorkers:'block'});
 try{
  const server=require('node:http').createServer((req,res)=>{
   if(req.url!=='/'){res.writeHead(404);res.end();return}
   res.setHeader('Content-Type','text/html; charset=utf-8');res.end(html);
  });
  await new Promise((resolve,reject)=>server.once('error',reject).listen(0,'127.0.0.1',resolve));
  server.unref();
  const url='http://127.0.0.1:'+server.address().port+'/';
  await page.route('**/*',r=>r.request().url()===url?r.continue():r.abort());
  await page.addInitScript(seed=>{
    localStorage.setItem('afpFtueOffV1','1');
    Math.random=()=>((seed=Math.imul(1664525,seed)+1013904223>>>0)/4294967296);
  },seed);
  try{await page.goto(url)}finally{server.close()}
  await page.evaluate(args=>{window.duel=afpDuel(true,...args);duel.start()},[id,seed,profiles,mode]);
  const seq=[0,0,0];
  let pending=Promise.resolve();
  function run(fn){const next=pending.then(fn);pending=next.then(()=>{});pending.catch(()=>{});return next}
  return {
   close:()=>page.close(),
   step(n=1){
    if(!Number.isSafeInteger(n)||n<1||n>200)throw Error('invalid step');
    return run(()=>page.evaluate(n=>duel.advance(n),n));
   },
   // Server-side bot for a seat whose player has been offline past the grace window (same rule as Kolosus).
   bot(seat){
    if(seat!==1&&seat!==2)throw Error('invalid seat');
    return run(()=>page.evaluate(i=>{const v=duel.viewFor(i),left=i===1;
     for(const cardId of v.own.hand)if(duel.play(i,{cardId,lane:Math.floor(v.snapshot.elapsed/3)%3,side:left?'ally':'enemy',x:left?.35:.65}))return true;
     return false},seat));
   },
   view(seat){
    if(seat!==1&&seat!==2)throw Error('invalid seat');
    return run(()=>page.evaluate(i=>duel.viewFor(i),seat));
   },
   play(seat,{type,seq:number,cardId,lane,x,matchId}){
    return run(async()=>{
     if(type!=='play'||matchId!==id||![1,2].includes(seat)||number!==seq[seat]+1||
       !Number.isInteger(lane)||lane<0||lane>2||!Number.isFinite(x)||x<0||x>1||
       !Number.isSafeInteger(cardId))return false;
     const accepted=await page.evaluate(([i,cmd])=>duel.play(i,cmd),[seat,{lane,cardId,x:seat===1?x:1-x,side:seat===1?'ally':'enemy'}]);
     if(accepted)seq[seat]=number;
     return accepted;
    });
   }
  };
 }catch(e){await page.close();throw e}
}
module.exports={compile,openDuel};
