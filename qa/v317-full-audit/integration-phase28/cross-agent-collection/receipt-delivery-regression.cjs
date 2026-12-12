'use strict';
// Real disposable SQLite; RPC is simulated, not a production/Supabase test.
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs'),os=require('node:os'),path=require('node:path');
const {openJournal}=require(process.env.RECEIPT_SOURCE||'./sunucu/kolosus/receipt.cjs');
const roster=['a','b','c','d'];
function fixture(t){const dir=fs.mkdtempSync(path.join(os.tmpdir(),'afp-receipt-')); const file=path.join(dir,'journal.sqlite');t.after(()=>fs.rmSync(dir,{recursive:true,force:true}));return file;}
const add=(j,n)=>{for(let i=1;i<=n;i++)j.commit('room-'+i,roster,'A')};
const rpc=fn=>({rpc:async(name,args)=>{assert.equal(name,'afp_four_result');assert.deepEqual(args.p_players,roster);assert.equal(args.p_winner,'A');return fn(args.p_room);}});
test('33 receipts: total pending count is not limited to the first 32',async t=>{
 const j=openJournal(fixture(t));t.after(()=>j.close());add(j,33);
 assert.deepEqual(await j.deliver(rpc(()=>({data:true}))),{delivered:32,pending:1});
 assert.deepEqual(await j.deliver(rpc(()=>({data:true}))),{delivered:1,pending:0});
});
test('32 repeatedly failing receipts cannot starve the 33rd',async t=>{
 const j=openJournal(fixture(t));t.after(()=>j.close());add(j,33);const calls=[];
 const client=rpc(id=>{calls.push(id);return id==='room-33'?{data:true}:{error:{message:'temporary error'}};});
 assert.deepEqual(await j.deliver(client),{delivered:0,pending:33});assert.equal(calls.length,32);
 assert.deepEqual(await j.deliver(client),{delivered:1,pending:32});assert.equal(calls.length,33);assert.equal(calls[32],'room-33');
 assert.deepEqual(await j.deliver(rpc(()=>({data:true}))),{delivered:32,pending:0});
});
test('lost RPC reply, restart and idempotent acknowledgement preserve a single receipt',async t=>{
 const file=fixture(t);let j=openJournal(file);const applied=new Set();let calls=0;
 assert.equal(j.commit('room-1',roster,'A').applied,true);
 assert.equal(j.commit('room-1',roster,'A').applied,false);
 assert.throws(()=>j.commit('room-1',roster,'B'),/conflicting/);
 assert.deepEqual(await j.deliver(rpc(id=>{calls++;applied.add(id);throw Error('lost reply');})),{delivered:0,pending:1});
 j.close();j=openJournal(file);t.after(()=>j.close());
 assert.deepEqual(await j.deliver(rpc(id=>{calls++;assert.ok(applied.has(id));return {data:false};})),{delivered:1,pending:0});
 assert.deepEqual(await j.deliver(rpc(()=>{throw Error('must not redeliver');})),{delivered:0,pending:0});
 assert.equal(calls,2);assert.equal(applied.size,1);
});
test('non-boolean and error replies stay pending; later valid acknowledgement drains',async t=>{
 const j=openJournal(fixture(t));t.after(()=>j.close());add(j,3);
 assert.deepEqual(await j.deliver(rpc(id=>id==='room-1'?{data:null}:id==='room-2'?{data:true,error:{message:'bad'}}:{data:true})),{delivered:1,pending:2});
 assert.deepEqual(await j.deliver(rpc(()=>({data:true}))),{delivered:2,pending:0});
});
test('continuous new arrivals do not postpone a previously failed receipt forever',async t=>{
 const j=openJournal(fixture(t));t.after(()=>j.close());add(j,33);
 const first=await j.deliver(rpc(id=>id==='room-1'?{error:{message:'temporary'}}:{data:true}));
 assert.deepEqual(first,{delivered:31,pending:2});
 for(let i=34;i<=66;i++)j.commit('room-'+i,roster,'A');
 assert.deepEqual(await j.deliver(rpc(()=>({data:true}))),{delivered:1,pending:34});
 let sawOld=false;
 assert.deepEqual(await j.deliver(rpc(id=>{if(id==='room-1')sawOld=true;return {data:true};})),{delivered:32,pending:2});
 assert.ok(sawOld);
 assert.deepEqual(await j.deliver(rpc(()=>({data:true}))),{delivered:2,pending:0});
});
