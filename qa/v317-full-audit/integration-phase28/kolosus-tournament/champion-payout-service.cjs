'use strict';
// Run as an isolated job with the payout login and the approved wallet login.
const {createChampionPayoutWorker}=require('./champion-payout-worker.cjs');

function createPayoutDb(connection){
 return {
   async rpc(name,args){
     let response;
     switch(name){
       case 'afp_kt_candidate_pending_champion_deliveries':
         response=await connection.query('SELECT public.afp_kt_candidate_pending_champion_deliveries() AS value');
         break;
       case 'afp_kt_candidate_confirm_champion_delivery':
         response=await connection.query(
           'SELECT public.afp_kt_candidate_confirm_champion_delivery($1,$2,$3) AS value',
           [args.p_reward_id,args.p_account,args.p_receipt_id]);
         break;
       default:throw Error('unsupported_payout_rpc');
     }
     return {data:response.rows[0].value};
   }
 };
}

function createWallet(connection){
 return {
   async deliverApprovedChampionReward({rewardId,account,tournamentId,finalMatchId,idempotencyKey}){
     const {rows}=await connection.query(
       'SELECT public.afp_wallet_deliver_approved_champion_reward($1,$2,$3,$4,$5) AS receipt',
       [rewardId,account,tournamentId,finalMatchId,idempotencyKey]);
     return rows[0].receipt;
   }
 };
}

async function run(){
 const {AFP_KT_PAYOUT_DATABASE_URL:payoutUrl,AFP_KT_WALLET_DATABASE_URL:walletUrl}=process.env;
 if(!payoutUrl||!walletUrl||payoutUrl===walletUrl)throw Error('separate_payout_and_wallet_connections_required');
 const {Pool}=require('pg');
 const options={max:1,connectionTimeoutMillis:5000,statement_timeout:5000};
 const payout=new Pool({...options,connectionString:payoutUrl});
 const wallet=new Pool({...options,connectionString:walletUrl});
 try{
   const drain=createChampionPayoutWorker({db:createPayoutDb(payout),wallet:createWallet(wallet)});
   const result=await drain();
   process.stdout.write(JSON.stringify(result)+'\n');
   if(result.failed)process.exitCode=1;
 }finally{
   await Promise.all([payout.end(),wallet.end()]);
 }
}

module.exports={createPayoutDb,createWallet};
if(require.main===module)run().catch(()=>{
 process.stderr.write('Kolosus champion payout configuration or database unavailable\n');
 process.exitCode=1;
});
