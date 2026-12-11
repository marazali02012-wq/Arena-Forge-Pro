\set ON_ERROR_STOP on
BEGIN;
DO $$
DECLARE
 tournament uuid:=gen_random_uuid(); final uuid:=gen_random_uuid();
 winner uuid:=gen_random_uuid(); loser uuid:=gen_random_uuid();
 finalists jsonb:=jsonb_build_array(winner,loser);
 entrants jsonb:=finalists||jsonb_build_array(gen_random_uuid(),gen_random_uuid());
 final_ref text:='qa-final:'||final; reward_ref text:='kolosus:'||tournament;
 pending jsonb; ready jsonb; complete jsonb; receipt jsonb;
BEGIN
 ready=jsonb_build_object('id',final,'round','final','slot',0,'players',finalists,
   'attempt',1,'status','ready','winner',null,'resultId',null);
 pending=jsonb_build_object('version',1,'id',tournament,'revision',0,'phase','final',
   'players',entrants,'matches',jsonb_build_array(ready),'champion',null,'rewardIntent',null);
 complete=pending||jsonb_build_object('revision',1,'phase','complete','champion',winner,
   'matches',jsonb_build_array(ready||jsonb_build_object('status','done','winner',winner,'resultId',final_ref)),
   'rewardIntent',jsonb_build_object('id','kolosus:'||tournament,'account',winner,'kind','champion','status','pending_policy'));

 INSERT INTO public.afp_kt_candidate_state(id,body) VALUES(tournament,pending);
 SET LOCAL ROLE service_role;
 IF NOT public.afp_kt_candidate_claim_room(tournament,final,finalists) THEN RAISE EXCEPTION 'claim failed'; END IF;
 IF public.afp_kt_candidate_champion_reward(tournament) IS NOT NULL THEN RAISE EXCEPTION 'premature reward'; END IF;
 BEGIN
  PERFORM public.afp_kt_candidate_pending_champion_deliveries();
  RAISE EXCEPTION 'relay read payout queue';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 BEGIN
   PERFORM public.afp_kt_candidate_cas(tournament,0,complete);
   RAISE EXCEPTION 'unverified final was accepted';
 EXCEPTION WHEN raise_exception THEN
   IF SQLERRM<>'verified_receipt_required' THEN RAISE; END IF;
 END;
 RESET ROLE;

 SET LOCAL ROLE afp_kt_verifier;
 PERFORM public.afp_kt_candidate_verified_put(jsonb_build_object(
   'verified',true,'confirmed',true,'kind','server_verified','resultId',final_ref,
   'matchId',final,'tournamentId',tournament,'players',finalists,'outcome','win','winner',winner));
 RESET ROLE;

 SET LOCAL ROLE service_role;
 BEGIN
   PERFORM public.afp_kt_candidate_cas(tournament,0,jsonb_set(complete,'{rewardIntent,account}',to_jsonb(loser)));
   RAISE EXCEPTION 'wrong beneficiary accepted';
 EXCEPTION WHEN raise_exception THEN
   IF SQLERRM<>'verified_transition_mismatch' THEN RAISE; END IF;
 END;
 IF NOT public.afp_kt_candidate_cas(tournament,0,complete) THEN RAISE EXCEPTION 'final commit failed'; END IF;
 IF public.afp_kt_candidate_cas(tournament,0,complete) THEN RAISE EXCEPTION 'stale final advanced again'; END IF;
 receipt=public.afp_kt_candidate_champion_reward(tournament);
 IF receipt IS DISTINCT FROM jsonb_build_object('tournamentId',tournament,'finalMatchId',final,
   'account',winner,'rewardId','kolosus:'||tournament,'status','pending_policy')
 THEN RAISE EXCEPTION 'wrong outbox receipt'; END IF;
 BEGIN
   PERFORM public.afp_kt_candidate_confirm_champion_delivery(reward_ref,winner,'qa-wallet-1');
   RAISE EXCEPTION 'relay confirmed champion delivery';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 RESET ROLE;

 SET LOCAL ROLE afp_kt_payout_writer;
 IF NOT (public.afp_kt_candidate_pending_champion_deliveries() @> jsonb_build_array(jsonb_build_object('rewardId',reward_ref,'account',winner,'tournamentId',tournament,'finalMatchId',final))) THEN RAISE EXCEPTION 'verified entitlement missing from payout queue'; END IF;
 BEGIN
   PERFORM public.afp_kt_candidate_confirm_champion_delivery(reward_ref,loser,'qa-wallet-1');
   RAISE EXCEPTION 'delivery accepted for wrong account';
 EXCEPTION WHEN raise_exception THEN
   IF SQLERRM<>'champion_entitlement_required' THEN RAISE; END IF;
 END;
 IF NOT public.afp_kt_candidate_confirm_champion_delivery(reward_ref,winner,'qa-wallet-1')
 THEN RAISE EXCEPTION 'first delivery not recorded'; END IF;
 IF public.afp_kt_candidate_confirm_champion_delivery(reward_ref,winner,'qa-wallet-1')
 THEN RAISE EXCEPTION 'delivery recorded twice'; END IF;
 BEGIN
   PERFORM public.afp_kt_candidate_confirm_champion_delivery(reward_ref,winner,'qa-wallet-2');
   RAISE EXCEPTION 'second receipt accepted';
 EXCEPTION WHEN raise_exception THEN
   IF SQLERRM<>'champion_delivery_conflict' THEN RAISE; END IF;
 END;
 IF EXISTS(SELECT 1 FROM jsonb_array_elements(public.afp_kt_candidate_pending_champion_deliveries()) AS q(x) WHERE x->>'rewardId'=reward_ref) THEN RAISE EXCEPTION 'delivered entitlement still pending'; END IF;
 RESET ROLE;

 SET LOCAL ROLE service_role;
 IF public.afp_kt_candidate_champion_reward(tournament)->>'status' IS DISTINCT FROM 'delivery_confirmed'
 THEN RAISE EXCEPTION 'delivery confirmation missing'; END IF;
 RESET ROLE;
 SET LOCAL ROLE authenticated;
 BEGIN
   PERFORM public.afp_kt_candidate_champion_reward(tournament);
   RAISE EXCEPTION 'unexpected client access';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 RESET ROLE;
 IF (SELECT count(*) FROM public.afp_kt_candidate_champion_rewards WHERE tournament_id=tournament)<>1
 THEN RAISE EXCEPTION 'unexpected reward count'; END IF;
END $$;
ROLLBACK;
