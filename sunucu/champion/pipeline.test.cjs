// Run after cloud.test.cjs, only in the temporary regression database.
const {Pool}=require('pg'),{randomUUID}=require('node:crypto');
const {createWallet,createPayoutDb}=require('./champion-payout-service.cjs');
const {createChampionPayoutWorker}=require('./champion-payout-worker.cjs');
const assert=require('node:assert/strict');
require('node:test')('verified final to worker to revisioned profile, no second payment',async t=>{
 const db=new Pool({max:1});t.after(()=>db.end());
 assert.equal(process.env.AFP_DISPOSABLE_DB,"yes","requires a disposable test database");
 const sql=name=>require('fs').readFileSync(__dirname+'/'+name+'.sql','utf8');
 await db.query(`CREATE ROLE afp_kt_verifier; CREATE ROLE afp_kt_recovery;
 ALTER TABLE afp_kt_candidate_champion_rewards RENAME TO wallet_fixture;
 ALTER TABLE afp_champion_credit_approval DROP CONSTRAINT afp_champion_credit_approval_reward_id_fkey;
 DELETE FROM afp_champion_credit_receipt; DELETE FROM afp_champion_credit_approval;
 CREATE TABLE afp_kt_candidate_state(id uuid primary key,body jsonb);
 CREATE TABLE afp_kt_candidate_verified_results(match_id uuid primary key,tournament_id uuid,result_id text,body jsonb);`);
 await db.query(sql('champion-reward-outbox'));
 await db.query(sql('champion-reward-delivery'));
 await db.query('ALTER TABLE afp_champion_credit_approval ADD FOREIGN KEY(reward_id) REFERENCES afp_kt_candidate_champion_rewards(reward_id)');
 const account=randomUUID(),id=randomUUID(),match=randomUUID(),reward='kolosus:'+id;
 const body={phase:'complete',champion:account,matches:[{id:match,resultId:'approved',round:'final',status:'done',winner:account}],
   rewardIntent:{id:reward,account,kind:'champion',status:'pending_policy'}};
 await db.query("insert into afp_kt_candidate_state values ($1,'{\"phase\":\"final\"}')",[id]);
 const finish=()=>db.query('update afp_kt_candidate_state set body=$1 where id=$2',[body,id]);
 await assert.rejects(finish(),/no rows/);
 await db.query("insert into afp_kt_candidate_verified_results values($1,$2,'approved',$3)",[match,id,{outcome:'win',winner:account}]);
 await finish();
 await db.query("insert into player_profiles(user_id,coins,level,save_data) values($1,20,1,'{\"credits\":20,\"level\":1}')",[account]);
 const login=role=>({async query(...args){
   const c=await db.connect();
   try{await c.query('set role '+role);return await c.query(...args)}
   finally{await c.query('reset role');c.release()}
 }});
 const drain=createChampionPayoutWorker({db:createPayoutDb(login('afp_kt_payout_writer')),wallet:createWallet(login('afp_wallet_writer'))});
 assert.deepEqual(await drain(),{busy:false,confirmed:0,failed:0});
 await db.query('insert into afp_champion_credit_approval values($1,8)',[reward]);
 assert.equal((await drain()).confirmed,1);
 assert.equal((await drain()).confirmed,0);
 const row=(await db.query('select coins,save_revision,save_data from player_profiles where user_id=$1',[account])).rows[0];
 assert.deepEqual(row,{coins:28,save_revision:'2',save_data:{credits:28,level:1}});
});
