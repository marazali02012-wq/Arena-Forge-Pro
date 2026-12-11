'use strict';
// QA-only delivery orchestration. The wallet adapter MUST be a trusted server
// implementation with durable atomic idempotency keyed by rewardId. No policy,
// item, amount, or credit is invented here, and no client input is accepted.
const uuid=x=>typeof x==='string'&&/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(x);
const receiptId=x=>typeof x==='string'&&/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$/.test(x);
function createChampionPayoutWorker({db,wallet,onError=()=>{}}){
 if(typeof db?.rpc!=='function'||typeof wallet?.deliverApprovedChampionReward!=='function')throw Error('trusted_wallet_required');
 let running=false;
 return async function drain(){
  if(running)return {busy:true,confirmed:0,failed:0};
  running=true;let confirmed=0,failed=0;
  try{
   const pending=await db.rpc('afp_kt_candidate_pending_champion_deliveries',{});
   if(pending?.error||!Array.isArray(pending?.data)||pending.data.length>32)throw Error('invalid_champion_queue');
   const seen=new Set();
   for(const row of pending.data){
    try{
     if(!uuid(row?.account)||!uuid(row?.tournamentId)||!uuid(row?.finalMatchId)||row.rewardId!=='kolosus:'+row.tournamentId||seen.has(row.rewardId))throw Error('invalid_champion_entitlement');
     seen.add(row.rewardId);
     const request={rewardId:row.rewardId,account:row.account,tournamentId:row.tournamentId,finalMatchId:row.finalMatchId,idempotencyKey:row.rewardId};
     const receipt=await wallet.deliverApprovedChampionReward(request);
     if(receipt?.durable!==true||receipt.rewardId!==request.rewardId||receipt.account!==request.account||!receiptId(receipt.receiptId))throw Error('invalid_wallet_receipt');
     const ack=await db.rpc('afp_kt_candidate_confirm_champion_delivery',{p_reward_id:request.rewardId,p_account:request.account,p_receipt_id:receipt.receiptId});
     if(ack?.error||typeof ack?.data!=='boolean')throw Error('champion_delivery_ack_failed');
     confirmed++;
    }catch(e){failed++;onError(e);}
   }
   return {busy:false,confirmed,failed};
  }finally{running=false;}
 };
}
module.exports={createChampionPayoutWorker};
