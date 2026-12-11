\set ON_ERROR_STOP on
BEGIN;
DO $$
DECLARE
 t uuid:=gen_random_uuid(); m uuid:=gen_random_uuid(); other_match uuid:=gen_random_uuid();
 rid uuid:=gen_random_uuid(); other_rid uuid:=gen_random_uuid();
 a uuid:=gen_random_uuid(); b uuid:=gen_random_uuid();
 players jsonb:=jsonb_build_array(a,b);
 profile text:='{"fixture":true,"trophies":19000}';
 captured text; journal_hash text; starter_hash text:=encode(sha256(convert_to(profile,'UTF8')),'hex');
 rec jsonb; paid jsonb; retry jsonb;
 started_ms bigint:=floor(extract(epoch FROM clock_timestamp())*1000)-120000;
 finish_ms bigint:=started_ms+104000;
 failed_role text;
BEGIN
 INSERT INTO public.afp_kt_candidate_state(id,body) VALUES(t,jsonb_build_object('phase','semifinal','matches',jsonb_build_array(
  jsonb_build_object('id',m,'players',players,'status','ready','round','semifinal'),
  jsonb_build_object('id',other_match,'players',players,'status','ready','round','semifinal'))));
 INSERT INTO public.afp_mode_matches(id,mode_id,server_room_id,status,build_id)
 VALUES(rid,'colossus',m::text,'matched','qa'),(other_rid,'colossus',other_match::text,'matched','qa');
 INSERT INTO public.afp_mode_match_players(match_id,user_id,seat)
 VALUES(rid,a,1),(rid,b,2),(other_rid,a,1),(other_rid,b,2);
 INSERT INTO public.afp_server_combat_profiles VALUES
 (a,1,profile,encode(sha256(convert_to(profile,'UTF8')),'hex'),'server_progression_v1',clock_timestamp()),
 (b,1,profile,encode(sha256(convert_to(profile,'UTF8')),'hex'),'server_progression_v1',clock_timestamp());
 INSERT INTO public.afp_player_trophies(user_id,trophies) VALUES(a,100),(b,100);

 SET LOCAL ROLE service_role;
 PERFORM public.afp_kt_candidate_claim_room(t,m,players);
 PERFORM public.afp_kt_candidate_claim_room(t,other_match,players);
 captured=public.afp_kt_candidate_capture_profiles(m,t,rid);
 BEGIN
  PERFORM public.afp_kt_candidate_settle_verified_trophies(m);
  RAISE EXCEPTION 'unverified payout accepted';
 EXCEPTION WHEN raise_exception THEN
  IF SQLERRM<>'verified_receipt_required' THEN RAISE; END IF;
 END;
 RESET ROLE;
 IF captured IS DISTINCT FROM (SELECT snapshot_hash FROM public.afp_kt_candidate_start_profiles WHERE match_id=m)
 OR (SELECT body->'players'->0->'rankedProgress'->>'trophies' FROM public.afp_kt_candidate_start_profiles WHERE match_id=m) IS DISTINCT FROM '100'
 THEN RAISE EXCEPTION 'rank projection or capture hash mismatch'; END IF;
 UPDATE public.afp_mode_matches SET status='finished',started_at=to_timestamp(started_ms/1000.0),
 finished_at=to_timestamp(finish_ms/1000.0) WHERE id=rid;

 SET LOCAL ROLE service_role;
 journal_hash=public.afp_kt_candidate_journal_put(jsonb_build_object('verified',false,
 'scope','server_observed_peer_relay','actions','[]'::jsonb,'issues','[]'::jsonb,
 'header',jsonb_build_object('version',1,'mode','colossus','seed',42,'startAt',started_ms,
 'matchId',m,'tournamentId',t,'recordId',rid,'players',jsonb_build_array(
  jsonb_build_object('seat',1,'userId',a),jsonb_build_object('seat',2,'userId',b))),
 'terminal',jsonb_build_object('endedAt',finish_ms,'kind','consensus','reason','objective','winnerSeat',2)));
 BEGIN
  PERFORM public.afp_kt_candidate_claim_verification(starter_hash);
  RAISE EXCEPTION 'relay can claim verification';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 BEGIN
  PERFORM public.afp_kt_candidate_claim_verification_pair(starter_hash,starter_hash);
  RAISE EXCEPTION 'relay can claim an approved profile pair';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 RESET ROLE;

 SET LOCAL ROLE afp_kt_verifier;
 IF public.afp_kt_candidate_claim_verification_pair(starter_hash,repeat('0',64)) IS NOT NULL
 THEN RAISE EXCEPTION 'unsupported opponent profile was queued'; END IF;
 IF public.afp_kt_candidate_claim_verification(repeat('0',64)) IS NOT NULL
 THEN RAISE EXCEPTION 'unsupported profile was queued'; END IF;
 IF public.afp_kt_candidate_claim_verification(starter_hash) IS DISTINCT FROM m
 THEN RAISE EXCEPTION 'finished journal was not queued'; END IF;
 IF public.afp_kt_candidate_claim_verification(starter_hash) IS NOT NULL
 THEN RAISE EXCEPTION 'active replay was claimed twice'; END IF;
 RESET ROLE;
 UPDATE public.afp_kt_candidate_verifier_leases SET retry_at=clock_timestamp()-interval '1 second' WHERE match_id=m;
 SET LOCAL ROLE afp_kt_verifier;
 IF public.afp_kt_candidate_claim_verification(starter_hash) IS DISTINCT FROM m
 THEN RAISE EXCEPTION 'expired replay was lost'; END IF;
 RESET ROLE;

 rec=jsonb_build_object('verified',true,'confirmed',true,'kind','server_verified','resultId','engine:'||m::text,
 'matchId',m,'tournamentId',t,'journalHash',journal_hash,'profileHash',captured,'players',players,
 'outcome','win','winner',a,'elapsedMs',103520,
 'engineBuildSha256','80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d');
 SET LOCAL ROLE afp_kt_verifier;
 IF NOT public.afp_kt_candidate_verified_put(rec) THEN RAISE EXCEPTION 'receipt missing'; END IF;
 RESET ROLE;
 UPDATE public.afp_kt_candidate_verifier_leases SET retry_at=clock_timestamp()-interval '1 second' WHERE match_id=m;
 SET LOCAL ROLE afp_kt_verifier;
 IF public.afp_kt_candidate_claim_verification(starter_hash) IS NOT NULL
 THEN RAISE EXCEPTION 'verified result was queued again'; END IF;
 RESET ROLE;
 FOREACH failed_role IN ARRAY ARRAY['anon','authenticated','afp_kt_verifier','afp_kt_progression_writer'] LOOP
  EXECUTE format('SET LOCAL ROLE %I',failed_role);
  BEGIN
   PERFORM public.afp_kt_candidate_settle_verified_trophies(m);
   RAISE EXCEPTION 'unexpected settlement privilege %',failed_role;
  EXCEPTION WHEN insufficient_privilege THEN NULL;
  END;
  RESET ROLE;
 END LOOP;

 SET LOCAL ROLE service_role;
 paid=public.afp_kt_candidate_settle_verified_trophies(m);
 retry=public.afp_kt_candidate_settle_verified_trophies(m);
 PERFORM public.afp_kt_candidate_capture_profiles(other_match,t,other_rid);
 RESET ROLE;
 IF paid->'newSettlement' IS DISTINCT FROM 'true'::jsonb
 OR paid->'receipt'->'ok' IS DISTINCT FROM 'true'::jsonb
 OR retry->'newSettlement' IS DISTINCT FROM 'false'::jsonb
 OR paid->'receipt' IS DISTINCT FROM retry->'receipt'
 OR (SELECT count(*) FROM public.afp_trophy_ledger WHERE match_id=m::text)<>2
 OR (SELECT trophies FROM public.afp_player_trophies WHERE user_id=a)<>125
 OR (SELECT trophies FROM public.afp_player_trophies WHERE user_id=b)<>80
 THEN RAISE EXCEPTION 'expected one exact payout'; END IF;
 IF (SELECT body->'players'->0->'rankedProgress'->>'trophies' FROM public.afp_kt_candidate_start_profiles WHERE match_id=other_match) IS DISTINCT FROM '125'
 OR (SELECT body->'players'->0->'rankedProgress'->>'wins' FROM public.afp_kt_candidate_start_profiles WHERE match_id=other_match) IS DISTINCT FROM '1'
 OR (SELECT body->'players'->0->'rankedProgress'->>'trophies' FROM public.afp_kt_candidate_start_profiles WHERE match_id=m) IS DISTINCT FROM '100'
 THEN RAISE EXCEPTION 'profile progress missing or snapshot was rewritten'; END IF;

 UPDATE public.afp_mode_matches SET verified=false,result_json='{"kind":"peer_consensus"}' WHERE id=rid;
 IF NOT EXISTS(SELECT 1 FROM public.afp_mode_matches WHERE id=rid AND verified AND result_json->>'winner'=a::text)
 THEN RAISE EXCEPTION 'late relay write changed the independent result'; END IF;
END $$;
ROLLBACK;
