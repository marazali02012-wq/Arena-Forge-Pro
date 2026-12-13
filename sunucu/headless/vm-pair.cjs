'use strict';
// duel/browser-pair.cjs with the patched 327 client running in Node VMs instead of Chromium pages.
// Same localStorage fixture, same receipt RPC answer from PostgreSQL, same assertions.
// Real timers and a real `ws` WebSocket; no rendering. Not a device or browser test.
const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs');
const {WebSocket}=require('ws');
const {createEnvironment}=require('./dom-stub.cjs');
const {extract}=require('./vm-referee.cjs');
module.exports=async function pair(t,port,users,q){
 const html=require('../rc1/client.cjs').patch(fs.readFileSync(process.env.AFP_PACKAGE_HTML,'utf8'))
   .replaceAll('wss://arena-forge-online-server.onrender.com/ws','ws://127.0.0.1:'+port+'/ws');
 const scripts=extract(html);
 const timers=new Set();
 t.after(()=>{for(const [kind,id] of timers)kind==='i'?clearInterval(id):clearTimeout(id)});
 const clients=await Promise.all(users.map(async uid=>{
  const win=createEnvironment({autoQuery:true});
  const opened=[];
  const errors=[];
  Object.assign(win,{
   setTimeout:(f,ms,...a)=>{const id=setTimeout(()=>{try{typeof f==='function'&&f(...a)}catch(e){errors.push(e.message)}},ms);timers.add(['t',id]);return id},
   clearTimeout:id=>clearTimeout(id),
   setInterval:(f,ms,...a)=>{const id=setInterval(()=>{try{f(...a)}catch(e){errors.push(e.message)}},ms);timers.add(['i',id]);return id},
   clearInterval:id=>clearInterval(id),
   performance:{now:()=>performance.now(),mark(){},measure(){},getEntriesByName:()=>[],timeOrigin:performance.timeOrigin},
   WebSocket:class extends WebSocket{constructor(...a){super(...a);opened.push(this)}},
   fetch:async(input,init={})=>{
    const url=String(input?.url??input),method=(init.method||'GET').toUpperCase();
    if(url.endsWith('/rpc/afp_my_mode_receipt')&&method==='POST'){
     const auth=new Headers(init.headers).get('authorization');
     assert.equal(auth,'Bearer '+uid);
     const room=JSON.parse(init.body).p_room;
     const row=(await q("select jsonb_build_object('mode',mode,'revision',revision,'record',save_data->'afpModeRewards'->mode) r from afp_mode_receipts join player_profiles on user_id=account where account=$1 and room=$2",[uid,room])).rows[0];
     return new Response(JSON.stringify(row.r),{headers:{'Content-Type':'application/json'}});
    }
    throw new TypeError('network disabled: '+url);
   },
   Headers,Response,Request
  });
  const ctx=vm.createContext(win);
  const ls=win.localStorage;
  ls.setItem('afpFtueOffV1','1');
  ls.setItem('afpV165ActiveLocalUid',uid);
  ls.setItem('afpSupabaseSessionV1',JSON.stringify({access_token:uid,user:{id:uid},expires_at:Math.ceil(Date.now()/1000)+3600}));
  ls.setItem('afpCloudLastSeenV1',JSON.stringify({uid,revision:1,level:1,coins:0}));
  ls.setItem('afpManagedOwner',uid);
  scripts.forEach((code,i)=>{try{vm.runInContext(code,ctx,{filename:'client-'+i+'.js'})}catch(e){errors.push('script '+i+': '+e.message)}});
  const run=code=>vm.runInContext(code,ctx);
  if(!run('AFPLocalProfileV165.isCurrentContext()'))throw Error('stale local account');
  if(!run('afpManagedMode()'))throw Error('missing managed account');
  run(`(()=>{const start=window.afpFourSeat;window.afpFourSeat=(...args)=>{const adapter=start(...args);setInterval(()=>adapter.play(1),200);return adapter}})()`);
  return {win,run,errors,opened};
 }));
 for(const c of clients)c.run("AFPModeQueueV2.startModeQueue('arena','duel')");
 // AFP_PAIR_DROP=1: cut the first client's socket mid-match; the client must return on its own.
 if(process.env.AFP_PAIR_DROP==='1'){
  const c=clients[0];
  await new Promise((resolve,reject)=>{const end=Date.now()+60000;const t=setInterval(()=>{
   const ws=c.opened.at(-1);
   if(c.opened.length&&ws.readyState===1&&c.run('window.__AFPOnlineContext?.matchId')){clearInterval(t);setTimeout(()=>{ws.terminate();resolve()},300)}
   else if(Date.now()>end){clearInterval(t);reject(Error('no match to drop'))}
  },20)});
 }
 const done=c=>JSON.parse(c.win.localStorage.getItem('afpCloudLastSeenV1')).revision===2;
 const until=Date.now()+90000;
 while(!clients.every(done)&&Date.now()<until)await new Promise(r=>setTimeout(r,200));
 if(!clients.every(done)){
  for(const c of clients)console.log(c.run('[window.__AFPOnlineContext?.matchId,window.__AFPModeQueueStatus?.()?.active]'),c.errors.slice(0,5));
  throw Error('VM clients did not reach revision 2');
 }
 for(const c of clients)assert.equal(JSON.parse(c.win.localStorage.getItem('afpCloudLastSeenV1')).revision,2);
 if(process.env.AFP_PAIR_DROP==='1')assert(clients[0].opened.length>=2,'client did not reconnect');
 assert.equal((await q('select * from afp_mode_receipts')).rowCount,2);
 // AFP_PAIR_TROPHY=1: each client shows the trophy total of its own ledger row for this match, applied once.
 if(process.env.AFP_PAIR_TROPHY==='1')for(const [i,c] of clients.entries()){
  const row=(await q('select delta,trophies_after from afp_trophy_ledger where user_id=$1',[users[i]])).rows;
  assert.equal(row.length,1);
  assert.equal(c.run('window.profile.trophies'),row[0].trophies_after);
  assert.match(c.run("document.getElementById('rewardLine')?.textContent||''"),new RegExp('Kupa '+(row[0].delta>0?'\\+':'')+row[0].delta+', toplam '+row[0].trophies_after));
 }

 if(process.env.AFP_PAIR_LOG)for(const c of clients)console.log("[pair]",JSON.stringify({sockets:c.opened.length,errors:c.errors.length,first:c.errors.slice(0,3),distinct:[...new Set(c.errors)],seen:JSON.parse(c.win.localStorage.getItem("afpCloudLastSeenV1"))}));
 return clients.map(c=>c.errors);
};
