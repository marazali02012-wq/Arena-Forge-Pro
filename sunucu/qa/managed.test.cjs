const {chromium}=require('playwright'),assert=require('node:assert/strict');
require('node:test')('staged managed client consumes native mirrored state and one authenticated result',async t=>{
 const html=require('../rc1/client.cjs').patch(require('fs').readFileSync(process.env.AFP_PACKAGE_HTML,'utf8'));
 const server=require('node:http').createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(html)});
 server.listen(0,'127.0.0.1');await require('events').once(server,'listening');
 t.after(()=>server.close());
 const b=await chromium.launch({executablePath:process.env.CHROMIUM,args:['--disable-gpu']});
 t.after(()=>b.close());
 const p=await b.newPage({serviceWorkers:'block',viewport:{width:740,height:360}});
 const url='http://127.0.0.1:'+server.address().port+'/';
 await p.route('**/*',r=>r.request().url()===url?r.continue():r.abort());
 await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
 await p.goto(url);
 const result=await p.evaluate(async()=>{
   const calls=[];
   window.afpManagedMode=()=>true;
   window.afpReadMode=async(room,mode,store)=>{calls.push([room,mode]);return store({tokens:42,history:[],wins:1})};
   const s={readyState:1,close(){},send(){}};
   const adapter=afpFourSeat(false,'native',42,null,'arena');
   adapter.connect(s);
   const snap=AFPOnlineBattleInternal.createOnlineSnapshot();
   const send=i=>s.onmessage({data:JSON.stringify({type:i===1?'battle_state':'battle_result',matchId:'native',revision:i,seat:1,lastSeq:0,
    state:{snapshot:snap,own:{hand:[],cards:{},cap:3,gold:2}},result:i===1?null:{winnerSeat:1}})});
   send(1);send(2);send(3);
   await new Promise(resolve=>setTimeout(resolve,100));
   return {calls,note:document.getElementById('rewardLine')?.textContent};
 });
 assert.deepEqual(result.calls,[['native','arena']]);assert.match(result.note,/sunucu kaydından/);
});
