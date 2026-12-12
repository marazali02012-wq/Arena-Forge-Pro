const {openJournal}=require('./receipt.cjs'),assert=require('node:assert/strict');
require('node:test')('lost reply then server replay confirms once and retires outbox',async()=>{
 const journal=openJournal(':memory:');
 journal.commit('m1',['a','b','c','d'],'B');
 let calls=0;
 const client={async rpc(name,p){
   calls++;assert.equal(name,'afp_four_result');
   assert.deepEqual(p,{p_room:'m1',p_players:['a','b','c','d'],p_winner:'B'});
   if(calls===1)throw Error('lost response');
   return {data:false,error:null};
 }};
 assert.equal((await journal.deliver(client)).pending,1);
 assert.equal((await journal.deliver(client)).delivered,1);
 assert.equal((await journal.deliver(client)).delivered,0);
 assert.equal(calls,2);journal.close();
});
