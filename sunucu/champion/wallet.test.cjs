// Disposable PostgreSQL after trophy.test.cjs
const {Pool}=require('pg'),{randomUUID}=require('node:crypto');
const {createWallet}=require('./champion-payout-service.cjs');
const assert=require('node:assert/strict');
require('node:test')('approved final credits exactly once across concurrent wallet retries',async t=>{
 const db=new Pool();t.after(()=>db.end());
 assert.equal(process.env.AFP_DISPOSABLE_DB,"yes","requires a disposable test database");
 await db.query(`create role anon;create role service_role;create role afp_wallet_writer;create role afp_kt_payout_writer;
 create table player_profiles(user_id uuid primary key,coins integer,save_data jsonb);
 create table afp_kt_candidate_champion_rewards(reward_id text primary key, account_id uuid,tournament_id uuid,final_match_id uuid);`);
 await db.query(require('fs').readFileSync(__dirname+'/wallet.sql','utf8'));
 const account=randomUUID(),tournamentId=randomUUID(),finalMatchId=randomUUID(),rewardId='kolosus:'+tournamentId;
 const deliver=(extra={})=>createWallet(db).deliverApprovedChampionReward({account,tournamentId,finalMatchId,rewardId,idempotencyKey:rewardId,...extra});
 await db.query('insert into afp_kt_candidate_champion_rewards values($1,$2,$3,$4)',[rewardId,account,tournamentId,finalMatchId]);
 await assert.rejects(deliver(),/approved_entitlement/);
 await db.query('insert into afp_champion_credit_approval values($1,7)',[rewardId]);
 await assert.rejects(deliver(),/consistent_profile/);
 await db.query(`insert into player_profiles values($1,12,'{"credits":12,"level":5}')`,[account]);
 await assert.rejects(deliver({account:randomUUID()}),/approved_entitlement/);
 await assert.rejects(deliver({idempotencyKey:'other'}),/invalid_reward_key/);
 const results=await Promise.all(Array.from({length:16},()=>deliver()));
 assert.equal(new Set(results.map(r=>r.receiptId)).size,1);
 assert.deepEqual((await db.query('select coins,save_data from player_profiles')).rows,[{coins:19,save_data:{credits:19,level:5}}]);
});
