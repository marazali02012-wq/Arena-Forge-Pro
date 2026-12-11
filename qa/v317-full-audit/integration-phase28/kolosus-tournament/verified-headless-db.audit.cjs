'use strict';
// Use a disposable loopback PostgreSQL database with the isolated QA migrations.
const assert=require('node:assert/strict');
const {execFileSync}=require('node:child_process');
const {createHash,randomUUID}=require('node:crypto');
const {readFileSync}=require('node:fs');
const {join}=require('node:path');
const {Client}=require('pg');
const {createHeadlessReplay}=require('./verified-match-worker.cjs');
const {createVerificationStep}=require('./verified-queue-worker.cjs');
const {createResultReader,createResultPump,createTrophySettler}=require('./verified-result-pump.cjs');
const {createStore}=require('./binding.cjs');
const bracket=require('./bracket.cjs');

const endpoint=new URL(process.env.PGURL);
assert(['127.0.0.1','localhost'].includes(endpoint.hostname));
const schedule=[
 [100,1,'af37_cuce_savasci'],[100,2,'af37_kilicli_asker'],[200,1,'af37_dovus_ustasi'],
 [400,1,'afn_alize_bicakli'],[600,1,'af37_zehirci'],[800,1,'af37_isik_sifacisi'],
 [900,1,'mage'],[1000,1,'afn_donuk_mizrakci'],[1100,1,'af37_orman_okcu'],
 [1200,1,'af37_iskelet_savasci'],[1200,1,'af37_kilicli_asker'],[1400,1,'mage']
];

async function run(){
 const client=new Client({connectionString:endpoint.href});
 await client.connect();
 await client.query('BEGIN');
 const query=(sql,values)=>client.query(sql,values);
 function rpc(role){
   return {rpc:async(name,args)=>{
     assert.match(name,/^afp_kt_[a-z_]+$/);
     const values=Object.values(args);
     const list=Object.keys(args).map((key,i)=>{
       assert.match(key,/^p_[a-z0-9_]+$/);
       return key+' => $'+(i+1);
     });
     await query('SET LOCAL ROLE '+role);
     const row=await query('SELECT public.'+name+'('+list.join(',')+') AS result',values);
     await query('RESET ROLE');
     return {data:row.rows[0].result,error:null};
   }};
 }
 try{
   const [recordId,a,b,c,d]=Array.from({length:5},()=>randomUUID());
   const ids=[a,b];
   const start=Date.now()-150000,end=start+120000;
   const relay=rpc('service_role'),writer=rpc('afp_kt_progression_writer'),verifier=rpc('afp_kt_verifier');
   const store=createStore(relay);
   let state=bracket.create();
   const tournamentId=state.id;
   assert(await store.create(state));
   for(const account of [a,b,c,d])state=await bracket.transact(store,tournamentId,s=>bracket.join(s,account));
   const matchId=state.matches[0].id;
   await query("INSERT INTO public.afp_mode_matches(id,mode_id,server_room_id,build_id) VALUES($1,'colossus',$2,'qa')",[recordId,matchId]);
   await query('INSERT INTO public.afp_mode_match_players(match_id,user_id,seat) VALUES($1,$2,1),($1,$3,2)',[recordId,a,b]);
   await query('INSERT INTO public.afp_player_trophies(user_id,trophies) VALUES($1,100),($2,100)',ids);
   const raw=readFileSync(process.argv[3],'utf8');
   const digest=createHash('sha256').update(raw).digest('hex');
   const syncProgression=process.argv[4]==='--progression';
   const opponentRaw=(process.argv[4]==='--advanced'||syncProgression)?execFileSync('python3',[
     join(__dirname,'headless-result.audit.py'),'--advanced-fixture',process.argv[3]
   ],{encoding:'utf8'}):undefined;
   const opponentSha256=opponentRaw===undefined?undefined:createHash('sha256').update(opponentRaw).digest('hex');
   if(syncProgression){
     const sync=id=>writer.rpc('afp_kt_sync_server_combat_profile',{p_user:id});
     await query('SAVEPOINT check_missing_export');
     await assert.rejects(()=>sync(a),/progression_source_unavailable/);
     await query('ROLLBACK TO SAVEPOINT check_missing_export');
     await query(`CREATE TABLE public.qa_combat_progression(user_id uuid PRIMARY KEY,revision bigint,profile text);
       CREATE VIEW public.afp_progression_combat_export AS SELECT * FROM public.qa_combat_progression;`);
     await query('INSERT INTO public.qa_combat_progression VALUES($1,40,$3),($2,40,$3)',[a,b,raw]);
     for(const id of ids)assert.equal((await sync(id)).data,'1');
     await query('UPDATE public.qa_combat_progression SET revision=42,profile=$2 WHERE user_id=$1',[b,opponentRaw]);
     assert.equal((await sync(b)).data,'2');
     assert.equal((await sync(b)).data,'2');
     await query('SAVEPOINT check_rewritten_revision');
     await query('UPDATE public.qa_combat_progression SET profile=$2 WHERE user_id=$1',[b,raw]);
     await assert.rejects(()=>sync(b),/progression_source_revision_conflict/);
     await query('ROLLBACK TO SAVEPOINT check_rewritten_revision');
     await query('SAVEPOINT check_relay');
     await assert.rejects(()=>relay.rpc('afp_kt_sync_server_combat_profile',{p_user:b}),/permission denied/);
     await query('ROLLBACK TO SAVEPOINT check_relay');
   }else{
     for(const [i,id] of ids.entries()){
       const version=await writer.rpc('afp_kt_publish_combat_profile',{p_user:id,p_expected_revision:0,p_profile:i===1?(opponentRaw??raw):raw});
       assert.equal(version.data,'1');
     }
   }
   await relay.rpc('afp_kt_candidate_claim_room',{p_tournament:tournamentId,p_match:matchId,p_players:JSON.stringify(ids)});
   await relay.rpc('afp_kt_candidate_capture_profiles',{p_match:matchId,p_tournament:tournamentId,p_record:recordId});
   if(syncProgression){
     // The next profile revision may change, but this match must use its frozen loadout.
     await query('UPDATE public.qa_combat_progression SET revision=43,profile=$2 WHERE user_id=$1',[b,raw]);
     assert.equal((await writer.rpc('afp_kt_sync_server_combat_profile',{p_user:b})).data,'3');
   }
   await query("UPDATE public.afp_mode_matches SET status='finished',started_at=to_timestamp($2/1000.0),finished_at=to_timestamp($3/1000.0) WHERE id=$1",[recordId,start,end]);

   const seqs=[0,0];
   const matchSchedule=opponentRaw===undefined?schedule:[...schedule,[500,2,null]].sort((a,b)=>a[0]-b[0]);
   const actions=matchSchedule.map(([frame,seat,heroType],i)=>({
     seq:i+1,seat,receivedAt:start+frame*40,actionType:heroType?'playCard':'castAbility',
     payload:{...(heroType?{heroType,lane:seat===1?1:2,x:.39,deployMode:'normal'}:{slot:0,lane:1,x:.6}),_net:{matchId,userId:ids[seat-1],seat,seq:++seqs[seat-1]}}
   }));
   const journal={verified:false,scope:'server_observed_peer_relay',issues:[],actions,
     header:{version:1,mode:'colossus',seed:42,startAt:start,matchId,tournamentId,recordId,players:ids.map((userId,i)=>({seat:i+1,userId}))},
     terminal:{kind:'consensus',reason:'objective',winnerSeat:2,endedAt:end}};
   await relay.rpc('afp_kt_candidate_journal_put',{p_body:journal});

   const replay=createHeadlessReplay({htmlPath:process.argv[2],starterSha256:digest,opponentSha256});
   const verifyNext=createVerificationStep({verifierDb:verifier,starterSha256:digest,opponentSha256,replay:input=>{
     assert.deepEqual(input.players.map(p=>p.rankedProgress.trophies),[100,100]);
     assert.deepEqual(input.players.map(p=>p.profileSha256),[digest,opponentSha256??digest]);
     return replay(input).then(computed=>{
       if(opponentRaw!==undefined){
         assert(computed.projected[0].spawned.length>0);
         assert(computed.projected[0].spawned.every(unit=>unit.level===12));
         assert(computed.projected[1].spell.multiplier>1);
         assert(computed.minHp<1000);
       }
       return computed;
     });
   }});
   const invalid=createVerificationStep({verifierDb:verifier,starterSha256:digest,opponentSha256,replay:async()=>({})});
   if(opponentSha256!==undefined){
     const wrongOrder=createVerificationStep({verifierDb:verifier,starterSha256:opponentSha256,opponentSha256:digest,replay});
     assert.equal(await wrongOrder(),null);
   }
   await assert.rejects(()=>invalid(),/independent_terminal_required/);
   assert.equal(await verifyNext(),null);
   await query("UPDATE public.afp_kt_candidate_verifier_leases SET retry_at=clock_timestamp()-interval '1 second' WHERE match_id=$1",[matchId]);
   const result=await verifyNext();
   assert(result.inserted);
   assert.equal(result.record.matchId,matchId);
   assert.equal(result.record.winner,a);
   assert.equal(await verifyNext(),null);
   const settle=createTrophySettler(relay);
   let first;
   const pump=createResultPump({store,reader:createResultReader(relay),settle:async id=>{first=await settle(id);}});
   assert.deepEqual(await pump(),{busy:false,applied:1,failed:0});
   assert.deepEqual(await pump(),{busy:false,applied:0,failed:0});
   const retry=await settle(matchId);
   assert.equal(first.newSettlement,true);
   assert.equal(retry.newSettlement,false);
   assert.deepEqual(first.receipt,retry.receipt);
   assert.equal(first.receipt.winner.after,125);
   assert.equal(first.receipt.loser.after,80);
   const final=await query('SELECT verified,result_json FROM public.afp_mode_matches WHERE id=$1',[recordId]);
   assert(final.rows[0].verified);
   assert.equal(final.rows[0].result_json.winner,a);
   state=await store.load(tournamentId);
   assert.equal(state.matches[0].winner,a);
   assert.equal(state.matches[0].resultId,result.record.resultId);
   const ledger=await query('SELECT count(*)::integer AS n FROM public.afp_trophy_ledger WHERE match_id=$1',[matchId]);
   assert.equal(ledger.rows[0].n,2);
   console.log(JSON.stringify({elapsedMs:result.record.elapsedMs,terminalHash:result.record.terminalHash,
     advancedOpponent:opponentRaw!==undefined,syncProgression,peerWinnerIgnored:true,winnerTrophies:125,loserTrophies:80,ledgerEntries:2,retryPaid:false}));
 }finally{
   await query('ROLLBACK');
   await client.end();
 }
}
run().catch(error=>{console.error(error,error.cause?.stderr);process.exitCode=1;});
