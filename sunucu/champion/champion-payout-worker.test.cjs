'use strict';
// In-memory durable-idempotency contract fixture: not an actual wallet.
const {test}=require('node:test'),a=require('node:assert/strict');
const {createChampionPayoutWorker}=require('./champion-payout-worker.cjs');
const tournamentId='10000000-0000-4000-8000-000000000001',account='20000000-0000-4000-8000-000000000001',finalMatchId='30000000-0000-4000-8000-000000000001';
const row={tournamentId,account,finalMatchId,rewardId:'kolosus:'+tournamentId};
function fixture(){
 const paid=new Map(),acknowledged=new Map(),requests=[],acks=[];
 let failAck=false;
 const wallet={async deliverApprovedChampionReward(r){
  requests.push(r);a.equal(r.idempotencyKey,r.rewardId);
  if(!paid.has(r.rewardId))paid.set(r.rewardId,{durable:true,receiptId:'wallet-1',rewardId:r.rewardId,account:r.account});
  return paid.get(r.rewardId);
 }};
 const db={async rpc(name,args){
  if(name==='afp_kt_candidate_pending_champion_deliveries')return {data:acknowledged.has(row.rewardId)?[]:[row]};
  a.equal(name,'afp_kt_candidate_confirm_champion_delivery');acks.push(args);
  if(failAck){failAck=false;return {error:{message:'lost response'}};}
  a.equal(args.p_account,account);a.equal(args.p_reward_id,row.rewardId);a.equal(args.p_receipt_id,'wallet-1');
  const first=!acknowledged.has(row.rewardId);acknowledged.set(row.rewardId,args.p_receipt_id);return {data:first};
 }};
 return {db,wallet,paid,acknowledged,requests,acks,failNextAck:()=>{failAck=true}};
}
test('reward remains pending until durable delivery; restart retry reuses wallet idempotency key',async()=>{
 const f=fixture();f.failNextAck();
 a.deepEqual(await createChampionPayoutWorker(f)(),{busy:false,confirmed:0,failed:1});
 a.equal(f.paid.size,1);a.equal(f.acknowledged.size,0);
 a.deepEqual(await createChampionPayoutWorker(f)(),{busy:false,confirmed:1,failed:0});
 a.equal(f.paid.size,1);a.equal(f.acknowledged.size,1);
 a.deepEqual(f.requests[0],f.requests[1]);a.equal(f.acks.length,2);
 a.deepEqual(await createChampionPayoutWorker(f)(),{busy:false,confirmed:0,failed:0});
});
test('two independent workers use same immutable idempotency key and one wallet receipt',async()=>{
 const f=fixture();
 const out=await Promise.all([createChampionPayoutWorker(f)(),createChampionPayoutWorker(f)()]);
 a.equal(out.reduce((n,x)=>n+x.failed,0),0);
 a.equal(f.paid.size,1);a.equal(f.acknowledged.size,1);a.equal(f.requests.length,2);
 a.deepEqual(f.requests[0],f.requests[1]);
});
test('same process overlap returns busy; queue resumes after completion',async()=>{
 const f=fixture(),drain=createChampionPayoutWorker(f);
 const pending=drain();a.deepEqual(await drain(),{busy:true,confirmed:0,failed:0});
 a.equal((await pending).confirmed,1);a.equal((await drain()).confirmed,0);
});
test('unapproved or mismatched wallet receipt never acknowledges delivery',async()=>{
 for(const patch of [{durable:false},{account:finalMatchId},{rewardId:'other'},{receiptId:'bad receipt'}]){
  const f=fixture();const wallet={async deliverApprovedChampionReward(r){return {...await f.wallet.deliverApprovedChampionReward(r),...patch}}};
  a.equal((await createChampionPayoutWorker({...f,wallet})()).failed,1);a.equal(f.acks.length,0);
 }
});
test('invalid entitlement or unavailable queue fails closed before wallet call',async()=>{
 const f=fixture();
 const db={async rpc(){return {data:[{...row,rewardId:'bad'}]}}};
 a.equal((await createChampionPayoutWorker({db,wallet:f.wallet})()).failed,1);a.equal(f.requests.length,0);
 await a.rejects(createChampionPayoutWorker({db:{async rpc(){return {error:'unavailable'}}},wallet:f.wallet})(),/invalid_champion_queue/);
 a.throws(()=>createChampionPayoutWorker({db:f.db}),/trusted_wallet_required/);
});
