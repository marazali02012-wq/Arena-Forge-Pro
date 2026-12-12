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
