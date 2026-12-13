'use strict';
const vm=require('node:vm'),fs=require('node:fs'),{EventEmitter}=require('node:events'),assert=require('node:assert/strict'),{createHash}=require('node:crypto');
const src=fs.readFileSync(process.argv[2],'utf8');const cases=[];
class Peer extends EventEmitter{
 constructor(){super();this.nativeDuel=true;this.readyState=1;this.bufferedAmount=0;this.messages=[];this.afterClose=0;this.forceSendFailure=false}
 send(s){if(this.readyState!==1){this.afterClose++;throw Error('peer closed')};if(this.forceSendFailure)throw Error('ordinary terminal transport error');this.messages.push(JSON.parse(s))}
 close(){if(this.readyState===1){this.readyState=3;this.emit('close')}}
}
function gate(){let release;const promise=new Promise(resolve=>release=resolve);return {promise,release}}
async function run(label,{drop=[],before=false,fail=false,transportFail=-1,viewDrop=-1,viewFail=-1,ackData=2,expected=[1,1]}={}){
 const ws=[new Peer(),new Peer()],users=['a','b'],callbacks=new Set(),calls=[],dbGate=gate(),waiting=gate();
 const admin={from:()=>({select:()=>({in:async()=>({data:users.map(user_id=>({user_id,server_managed:true}))})})}),rpc:async(...a)=>{calls.push(a);waiting.release();return dbGate.promise}};
 let steps=0;const viewEntered=gate(),viewResume=gate();
 const f={module:{exports:{}},require:id=>id==='node:crypto'?require(id):id.includes('profiles')?{gearSlots:()=>[],loadProfiles:async()=>[{},{}]}:id.includes('referee')?{compile:()=>'',openDuel:async()=>({step:async()=>({verdict:++steps===1?null:{winnerSeat:2,captures:[0,0,0]}}),view:async seat=>{if(steps===2&&seat===viewDrop+1){viewEntered.release();await viewResume.promise}if(steps===2&&seat===viewFail+1)throw Error("ordinary terminal render failure");return {}}})}:{chromium:{launch:async()=>({close:async()=>{}})}},setInterval:c=>(callbacks.add(c),c),clearInterval:c=>callbacks.delete(c)};
 vm.runInNewContext(src,f);const host=f.module.exports.factory({},admin);
 await host.start('arena',ws.map((w,i)=>({ws:w,user:{id:users[i],isGuest:false},trophies:100})));
 assert(ws.every(p=>p.messages[0]?.type==='match_found'));assert.equal(callbacks.size,1);
 const tick=[...callbacks][0]; await tick();
 assert.deepEqual(ws.map(p=>p.messages.filter(m=>m.type==='battle_state').map(m=>m.revision)),[[1],[1]]);
 if(before){drop.forEach(i=>ws[i].close());await tick()}
 else{
  const pending=tick();await waiting.promise;
  assert.equal(calls.length,1);assert(ws.every(p=>!p.messages.some(m=>m.type==='battle_result')));
  drop.forEach(i=>ws[i].close());if(transportFail>=0)ws[transportFail].forceSendFailure=true;
  await tick();assert.equal(calls.length,1);
  dbGate.release(fail?{error:Error('mock DB unavailable')}:{data:ackData});
  if(viewDrop>=0){await viewEntered.promise;ws[viewDrop].close();viewResume.release()}
  await pending;
 }
 const terminal=ws.map(p=>p.messages.filter(m=>m.type==='battle_result'));
 const result={label,results:terminal.map(a=>a.length),afterClose:ws.map(p=>p.afterClose),settlements:calls.length,callbacks:callbacks.size,reserved:users.map(u=>host.has(u))};
 cases.push(result);
 assert.deepEqual(result.results,expected);
 assert.deepEqual(result.afterClose,[0,0]);assert.equal(result.settlements,before?0:1);
 assert.equal(result.callbacks,0);assert.deepEqual(result.reserved,[false,false]);
 if(!before){assert.equal(calls[0][0],'afp_native_finish');assert.equal(calls[0][1].p_winner,2);assert.deepEqual(JSON.parse(JSON.stringify(calls[0][1].p_users)),users)}
 for(let i=0;i<2;i++)for(const m of terminal[i]){assert.equal(m.result.winnerSeat,2);assert.equal(m.seat,i+1);assert.equal(m.revision,2)}
}
(async()=>{let reds=0;for(const args of [
 ['ordinary connected'],['seat A disconnects during ACK',{drop:[0],expected:[0,1]}],['seat B disconnects during ACK',{drop:[1],expected:[1,0]}],
 ['both disconnect during ACK',{drop:[0,1],expected:[0,0]}],['DB rejects settlement',{fail:true,expected:[0,0]}],
 ['peer closes before verdict',{before:true,drop:[0],expected:[0,0]}],['already settled ACK (0)',{ackData:0}],
 ['terminal transport fails seat A',{transportFail:0,expected:[0,1]}],['terminal transport fails seat B',{transportFail:1,expected:[1,0]}],
 ['seat A disconnects during awaited view',{viewDrop:0,expected:[0,1]}],['seat B disconnects during awaited view',{viewDrop:1,expected:[1,0]}],
 ['seat A terminal view rejects',{viewFail:0,expected:[0,1]}],['seat B terminal view rejects',{viewFail:1,expected:[1,0]}]
]){try{await run(...args);cases.at(-1).status='PASS'}catch(e){reds++; const cur=cases.at(-1);if(cur?.label===args[0]){cur.status='RED';cur.error=e.message}else cases.push({label:args[0],status:'RED',error:e.message})}}
console.log(JSON.stringify({sha256:createHash('sha256').update(src).digest('hex'),pass:cases.length-reds,total:cases.length,cases},null,2));process.exitCode=reds?1:0})().catch(e=>{console.error(e);process.exitCode=1});
