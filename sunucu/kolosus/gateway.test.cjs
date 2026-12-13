const test=require('node:test'),assert=require('node:assert/strict'),{EventEmitter}=require('node:events');
const {gateway}=require('./gateway.cjs');
test('verified Supabase identity overrides client claims; guests, stale builds, duplicates and hot accounts excluded',async()=>{
 const ids=[],users={a:{id:'a'},b:{id:'b'},c:{id:'c'},d:{id:'d'},busy:{id:'busy'},anon:{id:'anon',is_anonymous:true}};
 const gate=gateway({buildId:'v',protocol:1,occupied:id=>id==='busy',
   authClient:{auth:{getUser:async token=>({data:{user:users[token]}})}},
   createMatch:()=>({attach:id=>{ids.push(id);return {ok:true}}})});
 const connect=async(token,extra={})=>{
   const ws=Object.assign(new EventEmitter(),{readyState:1,send(){},close(){this.readyState=3;this.emit('close')}});
   await gate.join(ws,{type:'hello',userId:'forged',accessToken:token,partySize:4,modeId:'colossus',protocolVersion:1,buildId:'v',...extra});
   return ws;
 };
 for(const t of ['guest:x','bad','anon','busy'])await assert.rejects(connect(t));
 await assert.rejects(connect('a',{buildId:'old'}));
 await connect('a');assert.equal((await connect('a')).readyState,3);
 for(const id of ['b','c','d'])await connect(id);
 assert.deepEqual(ids,['a','b','c','d']);
});
test('queue expiry: a player waiting only for a busy referee room is kept, a lone player still expires',async()=>{
 let reserved=1;
 const createMatch=()=>{throw Error('referee_capacity')};
 createMatch.status=()=>({capacity:1,reserved,blocked:0});
 const users=Object.fromEntries(['a','b','c','d','e'].map(id=>[id,{id}]));
 const gate=gateway({buildId:'v',protocol:1,occupied:()=>false,ttl:30,
   authClient:{auth:{getUser:async token=>({data:{user:users[token]}})}},createMatch});
 const connect=async token=>{
   const ws=Object.assign(new EventEmitter(),{readyState:1,send(raw){this.last=JSON.parse(raw)},close(code){this.code=code;this.readyState=3;this.emit('close')}});
   await gate.join(ws,{type:'hello',accessToken:token,partySize:4,modeId:'colossus',protocolVersion:1,buildId:'v'});
   return ws;
 };
 const four=[];for(const id of ['a','b','c','d'])four.push(await connect(id));
 await new Promise(r=>setTimeout(r,120));
 assert(four.every(ws=>ws.readyState===1&&ws.last.type==='queue_waiting'));
 for(const ws of four)ws.close();
 const lone=await connect('e');
 await new Promise(r=>setTimeout(r,80));
 assert.equal(lone.readyState,3);assert.equal(lone.code,4000);
});
