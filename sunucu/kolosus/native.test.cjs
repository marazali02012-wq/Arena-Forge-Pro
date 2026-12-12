const {chromium}=require('playwright'),fs=require('node:fs'),http=require('node:http');
const {WebSocketServer}=require('ws'),assert=require('node:assert/strict');
const {createSession}=require('./session.cjs');
const {once}=require('node:events');
const crypto=require('node:crypto');
const patch=require('../patch-cloud.cjs');
const src=fs.readFileSync(process.env.AFP_HTML,'utf8');
assert.equal(crypto.createHash('sha256').update(src).digest('hex'),'79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73');
const html=Buffer.from(patch(src).replace('window.AFPOnlineBattleInternal={',()=>fs.readFileSync(__dirname+'/native.js','utf8')+'\nwindow.AFPOnlineBattleInternal={'));
const server=http.createServer((req,res)=>{
 if(req.url!=='/'){res.writeHead(404);res.end();return}
 res.setHeader('Content-Type','text/html; charset=UTF-8');res.end(html);
});
const matchId='native01';
async function main(){
 server.listen(0,'127.0.0.1');await once(server,'listening');
 const origin='127.0.0.1:'+server.address().port;
 const ws=new WebSocketServer({server,path:'/ws',maxPayload:4096});
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||'/usr/bin/chromium',args:['--disable-gpu','--proxy-server=127.0.0.1:9','--disable-dev-shm-usage']});
 try{
 const errors=[];
 async function page(i){
   const p=await browser.newPage({viewport:{width:i%2?740:800,height:360}});
   p.on('pageerror',e=>errors.push(e.message));
   await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
   await p.goto('http://'+origin+'/',{timeout:90000});
   await p.evaluate(([ref,id])=>{window.f=afpFourSeat(ref,id,12345);if(ref)f.start()},[i===0,matchId]);
   return p;
 }
 const ref=await page(0);
 const clients=await Promise.all([1,2,3,4].map(page));
 let cache,started=false;
 async function update(n,cmd){
   cache=await ref.evaluate(([n,cmd])=>{
     const ok=cmd?f.play(...cmd):false;
     return {ok,stats:f.advance(n),views:[1,2,3,4].map(i=>f.viewFor(i))};
   },[n,cmd]);
 }
 await update(0);
 const engine={start(){started=true},viewFor:i=>cache.views[i-1],verdict:()=>cache.stats.verdict,
  async play(i,cmd){await update(0,[i,cmd]);return cache.ok}};
 const session=createSession(matchId,engine);
 const ids=new Map(clients.map((_,i)=>[crypto.randomUUID(),'test'+i]));
 const urls=[...ids.keys()].map(k=>'ws://'+origin+'/ws?t='+k);
 ws.on('connection',(socket,req)=>{
   const id=ids.get(new URL(req.url,'http://'+origin).searchParams.get('t'));
   if(!id||!session.attach(id,socket).ok)return socket.close();
 });
 const wait=async(p,expr)=>p.waitForFunction(expr,null,{timeout:20000});
 for(const [i,p] of clients.entries())await p.evaluate(url=>f.connect(url),urls[i]);
 await Promise.all(clients.map(p=>wait(p,()=>window.fourState)));
 assert(started);
 const states=()=>Promise.all(clients.map(p=>p.evaluate(()=>fourState)));
 const played=new Set();
 let bossHit=false,rejoined=false;
 for(let step=0;step<50&&!cache.stats.verdict;step++){
   if(step===3){
     await clients[2].evaluate(()=>f.drop());
     await wait(clients[0],()=>!fourState.connected[2]);
     const dropRevision=(await states())[0].revision;
     await clients[2].evaluate(url=>f.connect(url),urls[2]);
     await clients[2].waitForFunction(r=>fourState.revision>r&&fourState.connected[2],dropRevision);
     rejoined=true;
   }
   if(step<10){
    const before=await states();
    const sent=await Promise.all(clients.map((p,i)=>p.evaluate(l=>f.play(l),i%2)));
    await Promise.all(clients.map(async(p,i)=>{
      if(!sent[i])return;
      await p.waitForFunction(seq=>fourState.seq>seq||window.rejected===seq+1,before[i].seq,{timeout:15000});
      if(await p.evaluate(()=>!window.rejected))played.add(i);
    }));
   }
   await session.idle();
   await update(40);session.refresh();
   const when=cache.stats.elapsed;
   await Promise.all(clients.map(p=>p.waitForFunction(t=>fourState.elapsed>=t,when)));
   const rows=await states();
   assert.deepEqual(rows.map(r=>r.seat),[1,2,3,4]);
   for(const r of rows){
     assert.equal(r.hp,cache.stats.hp);
     assert.deepEqual(r.units,rows[0].units);
     assert.equal(r.score.ally,r.seat<=2?rows[0].score.ally:rows[0].score.enemy);
   }
   bossHit||=cache.stats.hp<1000;
   if(step%5===0)console.log(step,cache.stats,played.size);
 }
 const rows=await states();
 console.log({stats:cache.stats,played:played.size,bossHit,rejoined,results:rows.map(r=>r.result),errors:errors.slice(0,3)});
 assert.equal(played.size,4);assert(bossHit&&rejoined&&cache.stats.damage&&cache.stats.targets);
 assert(rows[0].result&&rows.every(r=>r.result.winner===cache.stats.verdict.winner));
 assert.equal(errors.length,0);
 }finally{await browser.close();ws.close()}
}
main().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>server.close());
