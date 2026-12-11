'use strict';
const {test}=require('node:test'),a=require('node:assert/strict');
const bracket=require('./bracket.cjs');
const {createResultPump}=require('./verified-result-pump.cjs');
function fixture(){
 let state=['a','b','c','d'].reduce(bracket.join,bracket.create());
 const m=state.matches[0],record={verified:true,confirmed:true,kind:'server_verified',resultId:'receipt-1',matchId:m.id,tournamentId:state.id,players:m.players,winner:'a',outcome:'win'};
 const calls=[],errors=[];let failCas=false,failPay=false;
 const store={load:async()=>structuredClone(state),compareAndSwap:async(id,rev,next)=>{calls.push('cas');if(failCas){failCas=false;return false;}a.equal(rev,state.revision);state=structuredClone(next);return true;}};
 const reader={pending:async()=>[{tournamentId:state.id,resultId:record.resultId}],get:async()=>structuredClone(record)};
 const settle=async id=>{calls.push('pay:'+id);if(failPay)throw Error('wallet_unavailable');};
 return {record,calls,errors,store,reader,settle,state:()=>state,failCas:()=>{failCas=true;},failPay:()=>{failPay=true;},drain:()=>createResultPump({store,reader,settle,onError:e=>errors.push(e.message)})()};
}
test('invalid tournament match, roster, winner and outcome never reach trophy settler',async()=>{
 for(const patch of [{matchId:'unknown'},{players:['a','c']},{winner:'c'},{outcome:'invalid'}]){
  const f=fixture();Object.assign(f.record,patch);a.deepEqual(await f.drain(),{busy:false,applied:0,failed:1});a.deepEqual(f.calls,[]);a.equal(f.state().matches[0].status,'ready');
 }
});
test('validated payout occurs before CAS and failure preserves ready match for retry',async()=>{
 const f=fixture();f.failPay();a.equal((await f.drain()).failed,1);a.deepEqual(f.calls,['pay:'+f.record.matchId]);a.equal(f.state().matches[0].status,'ready');
});
test('CAS retry preserves idempotent match key and commits only validated result',async()=>{
 const f=fixture();f.failCas();a.equal((await f.drain()).applied,1);a.deepEqual(f.calls,['pay:'+f.record.matchId,'cas','pay:'+f.record.matchId,'cas']);a.equal(f.state().matches[0].winner,'a');
});
test('conflicting late result never invokes payout; identical retry is safe',async()=>{
 const f=fixture();a.equal((await f.drain()).applied,1);f.calls.length=0;f.record.winner='b';a.equal((await f.drain()).failed,1);a.deepEqual(f.calls,[]);f.record.winner='a';a.equal((await f.drain()).applied,1);a.deepEqual(f.calls,['pay:'+f.record.matchId]);
});
