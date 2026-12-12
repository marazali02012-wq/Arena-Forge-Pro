const {Client}=require('pg'),assert=require('node:assert/strict'),{randomUUID}=require('node:crypto');
require('node:test')('champion ack requires actual account receipt after wallet commit and retry',async t=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 const c=new Client();await c.connect();t.after(()=>c.end());
 const q=(s,a)=>c.query(s,a);
 await q('BEGIN');
 try{
  await q(`create role afp_wallet_writer;create role afp_kt_payout_writer;create role afp_kt_verifier;create role afp_kt_recovery;
   create table afp_kt_candidate_champion_rewards(reward_id text primary key,account_id uuid,tournament_id uuid,final_match_id uuid,created_at timestamptz default now());`);
  for(const file of ['wallet','champion-reward-delivery'])await q(require('fs').readFileSync(__dirname+'/'+file+'.sql','utf8').replace(/^(BEGIN;|COMMIT;)$/gm,''));
  const uid=randomUUID(),tour=randomUUID(),final=randomUUID(),id='kolosus:'+tour;
  await q("insert into player_profiles(user_id,coins,save_data,server_managed) values($1,10,'{\"credits\":10}',true)",[uid]);
  await q('insert into afp_kt_candidate_champion_rewards values($1,$2,$3,$4)',[id,uid,tour,final]);
  await q(`insert into afp_kt_candidate_champion_rewards
    select 'kolosus:'||t,$1,t,gen_random_uuid(),now()-interval '1 day'
    from (select gen_random_uuid() t from generate_series(1,33)) older`,[uid]);
  const pending=async()=>(await q('select afp_kt_candidate_pending_champion_deliveries() batch')).rows[0].batch;
  assert.deepEqual(await pending(),[]);
  await q('insert into afp_champion_credit_approval values($1,15)',[id]);
  assert.deepEqual((await pending()).map(r=>r.rewardId),[id]);
  const ack=r=>q('select afp_kt_candidate_confirm_champion_delivery($1,$2,$3) ok',[id,uid,r]);
  const bad=async()=>{await q('savepoint fake');await assert.rejects(ack(randomUUID()),/wallet_receipt_required/);await q('rollback to fake')};
  await q('set local role afp_kt_payout_writer');await bad();
  await q('set local role afp_wallet_writer');
  const pay=async()=>(await q('select afp_wallet_deliver_approved_champion_reward($1,$2,$3,$4,$1) r',[id,uid,tour,final])).rows[0].r.receiptId;
  const receipt=await pay();assert.equal(await pay(),receipt);
  await q('set local role afp_kt_payout_writer');await bad();
  assert.equal((await ack(receipt)).rows[0].ok,true);assert.equal((await ack(receipt)).rows[0].ok,false);
  assert.deepEqual(await pending(),[]);
  await q('reset role');
  assert.deepEqual((await q('select coins,save_revision from player_profiles where user_id=$1',[uid])).rows[0],{coins:25,save_revision:'2'});
 }finally{await q('rollback')}
});
