'use strict';
// Run after the isolated champion outbox/delivery migrations on a disposable loopback DB.
const assert=require('node:assert/strict');
const {randomUUID}=require('node:crypto');
const {Pool}=require('pg');
const bracket=require('./bracket.cjs');
const {createChampionPayoutWorker}=require('./champion-payout-worker.cjs');

async function run(){
 const endpoint=new URL(process.env.PGURL);
 assert(['127.0.0.1','localhost'].includes(endpoint.hostname));
 const db=new Pool({connectionString:endpoint.href,statement_timeout:5000});
 const statements={
   afp_kt_candidate_pending_champion_deliveries:'SELECT public.afp_kt_candidate_pending_champion_deliveries() AS value',
   afp_kt_candidate_confirm_champion_delivery:'SELECT public.afp_kt_candidate_confirm_champion_delivery($1,$2,$3) AS value'
 };
 const payoutDb={rpc:async(name,{p_reward_id,p_account,p_receipt_id})=>{
   assert(Object.hasOwn(statements,name));
   const client=await db.connect();
   try{
     await client.query('BEGIN');
     await client.query('SET LOCAL ROLE afp_kt_payout_writer');
     const {rows}=await client.query(statements[name],name.endsWith('_deliveries')?[]:[p_reward_id,p_account,p_receipt_id]);
     await client.query('COMMIT');
     return {data:rows[0].value};
   }finally{
     await client.query('ROLLBACK');
     client.release();
   }
 }};
 try{
   const accounts=Array.from({length:4},()=>randomUUID());
   let state=accounts.reduce(bracket.join,bracket.create());
   for(const match of [...state.matches]){
     const resultId='qa:payout:'+match.id;
     const receipt={authoritative:true,resultId,matchId:match.id,tournamentId:state.id,
       players:match.players,outcome:'win',winner:match.players[0]};
     state=await bracket.settle(state,resultId,async()=>receipt);
   }
   const final=state.matches.find(match=>match.round==='final'),account=final.players[0];
   assert.equal(state.phase,'final');
   await db.query('INSERT INTO public.afp_kt_candidate_state(id,body,revision) VALUES($1,$2,$3)',[state.id,state,state.revision]);
   const ref='qa:payout:'+final.id;
   await db.query('SELECT public.afp_kt_candidate_claim_room($1,$2,$3)',[state.id,final.id,JSON.stringify(final.players)]);
   await db.query('SELECT public.afp_kt_candidate_verified_put($1)',[{verified:true,confirmed:true,kind:'server_verified',
     resultId:ref,matchId:final.id,tournamentId:state.id,players:final.players,outcome:'win',winner:account}]);
   const complete=await bracket.settle(state,ref,async()=>({authoritative:true,resultId:ref,matchId:final.id,
     tournamentId:state.id,players:final.players,outcome:'win',winner:account}));
   assert.equal((await db.query('SELECT public.afp_kt_candidate_cas($1,$2,$3) AS updated',[state.id,state.revision,complete])).rows[0].updated,true);

   // The wallet fixture commits a durable receipt separate from the acknowledgement.
   await db.query('CREATE TABLE qa_champion_wallet(reward_id text PRIMARY KEY, account uuid NOT NULL, receipt_id text NOT NULL)');
   const walletBarrier=Promise.withResolvers();
   let arrivals=0;
   const wallet={deliverApprovedChampionReward:async request=>{
     assert.equal(request.idempotencyKey,request.rewardId);
     if(++arrivals===2)walletBarrier.resolve();
     await walletBarrier.promise;
     await db.query('INSERT INTO qa_champion_wallet VALUES($1,$2,$3) ON CONFLICT (reward_id) DO NOTHING',
       [request.rewardId,request.account,randomUUID()]);
     const {rows:[row]}=await db.query('SELECT account,receipt_id FROM qa_champion_wallet WHERE reward_id=$1',[request.rewardId]);
     return {durable:true,rewardId:request.rewardId,account:row.account,receiptId:row.receipt_id};
   }};
   const worker=()=>createChampionPayoutWorker({db:payoutDb,wallet});
   const outcomes=await Promise.all([worker()(),worker()()]);
   assert.deepEqual(outcomes,Array.from({length:2},()=>({busy:false,confirmed:1,failed:0})));
   assert.equal((await worker()()).confirmed,0);
   const {rows}=await db.query('SELECT w.account FROM qa_champion_wallet w JOIN public.afp_kt_candidate_champion_deliveries d USING(reward_id,receipt_id)');
   assert.deepEqual(rows,[{account}]);
   console.log('PAYOUT DB PASS: verified final, one committed fixture wallet receipt and one delivery acknowledgement');
 }finally{
   await db.end();
 }
}
const deadline=setTimeout(()=>{console.error('champion_payout_audit_timeout');process.exit(1);},15000);
run().catch(error=>{console.error(error);process.exitCode=1;}).finally(()=>clearTimeout(deadline));
