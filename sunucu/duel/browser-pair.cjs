const {chromium}=require('playwright'),assert=require('node:assert/strict');
module.exports=async function pair(t,port,users,q){
 const html=require('../rc1/client.cjs').patch(require('fs').readFileSync(process.env.AFP_PACKAGE_HTML,'utf8'))
   .replaceAll('wss://arena-forge-online-server.onrender.com/ws','ws://127.0.0.1:'+port+'/ws');
 const server=require('node:http').createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(html)});
 server.listen(0,'127.0.0.1');await require('events').once(server,'listening');
 t.after(()=>server.close());
 const url='http://127.0.0.1:'+server.address().port+'/';
 const b=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--disable-gpu','--proxy-server=127.0.0.1:9']});
 t.after(()=>b.close());
 const pages=await Promise.all(users.map(async uid=>{
  const p=await b.newPage({serviceWorkers:'block',viewport:{width:740,height:360}});
  p.on('pageerror',e=>console.log(e.message.slice(0,120)));
  await p.route('**/*',async r=>{
   const req=r.request();
   if(req.url()===url)return r.continue();
   if(req.url().endsWith('/rpc/afp_my_mode_receipt')&&req.method()==='POST'){
    assert.equal(req.headers().authorization,'Bearer '+uid);
    const room=req.postDataJSON().p_room;
    const row=(await q("select jsonb_build_object('mode',mode,'revision',revision,'record',save_data->'afpModeRewards'->mode) r from afp_mode_receipts join player_profiles on user_id=account where account=$1 and room=$2",[uid,room])).rows[0];
    return r.fulfill({json:row.r,headers:{'Access-Control-Allow-Origin':'*'}});
   }
   if(req.method()==='OPTIONS')return r.fulfill({status:204,headers:{'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'* , authorization'}});
   return r.abort();
  });
  await p.addInitScript(uid=>{
   localStorage.setItem('afpFtueOffV1','1');
   localStorage.setItem('afpV165ActiveLocalUid',uid);
   localStorage.setItem('afpSupabaseSessionV1',JSON.stringify({access_token:uid,user:{id:uid},expires_at:Math.ceil(Date.now()/1000)+3600}));
   localStorage.setItem('afpCloudLastSeenV1',JSON.stringify({uid,revision:1,level:1,coins:0}));
   localStorage.setItem('afpManagedOwner',uid);
  },uid);
  await p.goto(url);
  await p.evaluate(uid=>{
   if(!AFPLocalProfileV165.isCurrentContext())throw Error('stale local account');
   if(!afpManagedMode())throw Error('missing managed account');
   const start=window.afpFourSeat;
   window.afpFourSeat=(...args)=>{const adapter=start(...args);setInterval(()=>adapter.play(1),200);return adapter};
  },uid);return p;
 }));
 await Promise.all(pages.map(p=>p.evaluate(()=>AFPModeQueueV2.startModeQueue('arena','duel'))));
 try{
  await Promise.all(pages.map(p=>p.waitForFunction(()=>JSON.parse(localStorage.getItem('afpCloudLastSeenV1')).revision===2||document.getElementById('rewardLine')?.textContent.includes('Bulut kaydını kontrol'),null,{timeout:90000})));
 }catch(e){
  for(const p of pages)console.log(await p.evaluate(()=>[window.__AFPOnlineContext?.matchId,document.querySelector('#rewardLine')?.textContent,window.__AFPModeQueueStatus?.()?.active]));
  throw e;
 }
 for(const p of pages)assert.equal(await p.evaluate(()=>JSON.parse(localStorage.getItem('afpCloudLastSeenV1')).revision),2);
 assert.equal((await q('select * from afp_mode_receipts')).rowCount,2);
};
