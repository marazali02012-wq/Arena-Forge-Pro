'use strict';
// Run after the isolated champion outbox/delivery migrations on a disposable loopback DB.
const assert=require('node:assert/strict');
const {randomUUID}=require('node:crypto');
const {Pool}=require('pg');
const bracket=require('./bracket.cjs');
const {execFile}=require('node:child_process');
const {promisify}=require('node:util');
const {join}=require('node:path');

async function run(){
 const endpoint=new URL(process.env.PGURL);
 assert(['127.0.0.1','localhost'].includes(endpoint.hostname));
 const db=new Pool({connectionString:endpoint.href,statement_timeout:5000});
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

   // Disposable fixture wallet with one committed receipt per idempotency key.
   await db.query(`
     CREATE TABLE qa_champion_wallet(reward_id text PRIMARY KEY, account uuid NOT NULL, receipt_id text NOT NULL);
     CREATE ROLE qa_wallet_login LOGIN PASSWORD 'qa-only-test-password';
     CREATE ROLE qa_payout_login LOGIN PASSWORD 'qa-only-test-password';
     GRANT afp_kt_payout_writer TO qa_payout_login;
     CREATE FUNCTION public.afp_wallet_deliver_approved_champion_reward(
       p_reward text,p_account uuid,p_tournament uuid,p_final uuid,p_key text
     ) RETURNS jsonb
     LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
     DECLARE item public.qa_champion_wallet%ROWTYPE;
     BEGIN
       IF p_key IS DISTINCT FROM p_reward OR p_key IS DISTINCT FROM 'kolosus:'||p_tournament::text
          OR p_final IS NULL THEN RAISE EXCEPTION 'invalid_wallet_request'; END IF;
       INSERT INTO public.qa_champion_wallet VALUES(p_key,p_account,gen_random_uuid())
       ON CONFLICT (reward_id) DO NOTHING;
       SELECT * INTO STRICT item FROM public.qa_champion_wallet WHERE reward_id=p_key;
       IF item.account IS DISTINCT FROM p_account THEN RAISE EXCEPTION 'invalid_wallet_account'; END IF;
       RETURN jsonb_build_object('durable',true,'rewardId',p_reward,'account',item.account,'receiptId',item.receipt_id);
     END $$;
     REVOKE ALL ON FUNCTION public.afp_wallet_deliver_approved_champion_reward(text,uuid,uuid,uuid,text) FROM PUBLIC;
     GRANT EXECUTE ON FUNCTION public.afp_wallet_deliver_approved_champion_reward(text,uuid,uuid,uuid,text) TO qa_wallet_login;
   `);
   function connection(role){
     const url=new URL(endpoint);
     url.username=role;
     url.password='qa-only-test-password';
     return url.href;
   }
   const payout=connection('qa_payout_login'),wallet=connection('qa_wallet_login');
   const service=async(payoutUrl, walletUrl)=>{
     const {stdout}=await promisify(execFile)(process.execPath,[join(__dirname,'champion-payout-service.cjs')],{
       env:{...process.env,AFP_KT_PAYOUT_DATABASE_URL:payoutUrl,AFP_KT_WALLET_DATABASE_URL:walletUrl},timeout:8000});
     return JSON.parse(stdout);
   };
   await assert.rejects(()=>service(wallet,payout),/database unavailable/);
   assert.equal((await db.query('SELECT count(*)::integer AS count FROM public.qa_champion_wallet')).rows[0].count,0);
   const outcomes=await Promise.all([service(payout,wallet),service(payout,wallet)]);
   assert(outcomes.every(result=>result.failed===0));
   assert(outcomes.some(result=>result.confirmed===1));
   assert.deepEqual(await service(payout,wallet),{busy:false,confirmed:0,failed:0});
   const {rows}=await db.query('SELECT w.account FROM qa_champion_wallet w JOIN public.afp_kt_candidate_champion_deliveries d USING(reward_id,receipt_id)');
   assert.deepEqual(rows,[{account}]);
   console.log('PAYOUT SERVICE PASS: isolated logins, swapped login rejected, one committed wallet receipt under retry');
 }finally{
   await db.end();
 }
}
const deadline=setTimeout(()=>{console.error('champion_payout_audit_timeout');process.exit(1);},15000);
run().catch(error=>{console.error(error);process.exitCode=1;}).finally(()=>clearTimeout(deadline));
