-- Isolated second line of defense: relay CAS cannot invent a match outcome.
-- Install only after persistence, queue, verified-results, room-claim and recovery.
BEGIN;
ALTER FUNCTION public.afp_kt_candidate_cas(uuid,bigint,jsonb) RENAME TO afp_kt_candidate_cas_internal;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_cas_internal(uuid,bigint,jsonb) FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;

CREATE FUNCTION public.afp_kt_candidate_ready(p_proposed jsonb,p_round text,p_slot integer,p_players jsonb,p_attempt integer,p_existing jsonb)
RETURNS jsonb LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE mid uuid;
BEGIN
 mid=(p_proposed->>'id')::uuid;
 IF mid IS NULL OR EXISTS(SELECT 1 FROM jsonb_array_elements(p_existing) a(x) WHERE x->>'id'=mid::text)
 OR EXISTS(SELECT 1 FROM public.afp_kt_candidate_room_claims WHERE match_id=mid)
 THEN RAISE EXCEPTION 'invalid_new_match'; END IF;
 RETURN jsonb_build_object('id',mid::text,'round',p_round,'slot',p_slot,'players',p_players,'attempt',p_attempt,'status','ready','winner',null,'resultId',null);
END $$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_ready(jsonb,text,integer,jsonb,integer,jsonb) FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;

CREATE FUNCTION public.afp_kt_candidate_cas(p_id uuid,p_revision bigint,p_next jsonb) RETURNS boolean
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE s jsonb; rev bigint; expected jsonb; ms jsonb; r jsonb; oldm jsonb; m jsonb; i integer;
 oldp jsonb; newp jsonb; added jsonb; removed jsonb; w0 text; w1 text; slot0 jsonb; slot1 jsonb;
BEGIN
 SELECT body,revision INTO s,rev FROM public.afp_kt_candidate_state WHERE id=p_id FOR UPDATE;
 IF NOT FOUND OR rev IS DISTINCT FROM p_revision THEN RETURN false; END IF;
 IF p_next IS NULL OR p_next->>'id' IS DISTINCT FROM p_id::text
 OR p_next->'revision' IS DISTINCT FROM to_jsonb(rev+1) THEN RAISE EXCEPTION 'invalid_transition'; END IF;
 expected=jsonb_set(s,'{revision}',to_jsonb(rev+1));
 IF s->>'phase'='queue' THEN
  oldp=s->'players';newp=p_next->'players';
  IF jsonb_typeof(newp) IS DISTINCT FROM 'array' THEN RAISE EXCEPTION 'invalid_roster'; END IF;
  SELECT coalesce(jsonb_agg(x ORDER BY ord),'[]') INTO added FROM jsonb_array_elements(newp) WITH ORDINALITY a(x,ord) WHERE NOT (oldp @> jsonb_build_array(x));
  SELECT coalesce(jsonb_agg(x ORDER BY ord),'[]') INTO removed FROM jsonb_array_elements(oldp) WITH ORDINALITY a(x,ord) WHERE NOT (newp @> jsonb_build_array(x));
  IF jsonb_array_length(added)=1 AND removed='[]' AND newp=oldp||added THEN NULL;
  ELSIF added='[]' AND jsonb_array_length(removed)=1 AND newp=(oldp-(removed->>0)) THEN NULL;
  ELSE RAISE EXCEPTION 'invalid_queue_change'; END IF;
  expected=jsonb_set(expected,'{players}',newp);
  IF jsonb_array_length(newp)=4 THEN
   slot0=public.afp_kt_candidate_ready(p_next->'matches'->0,'semifinal',0,jsonb_build_array(newp->0,newp->1),1,'[]');
   slot1=public.afp_kt_candidate_ready(p_next->'matches'->1,'semifinal',1,jsonb_build_array(newp->2,newp->3),1,jsonb_build_array(slot0));
   expected=jsonb_set(jsonb_set(expected,'{phase}','"semifinal"'),'{matches}',jsonb_build_array(slot0,slot1));
  END IF;
  IF p_next IS DISTINCT FROM expected THEN RAISE EXCEPTION 'invalid_queue_transition'; END IF;
  RETURN public.afp_kt_candidate_cas_internal(p_id,p_revision,p_next);
 END IF;
 IF s->>'phase' NOT IN ('semifinal','final') THEN RAISE EXCEPTION 'invalid_phase'; END IF;
 -- Exactly one ready match must change; use its immutable receipt, not next's winner.
 SELECT count(*) INTO i FROM jsonb_array_elements(s->'matches') WITH ORDINALITY a(x,ord)
 WHERE x IS DISTINCT FROM p_next->'matches'->((ord-1)::integer);
 IF i<>1 THEN RAISE EXCEPTION 'invalid_match_change'; END IF;
 SELECT x,(ord-1)::integer INTO oldm,i FROM jsonb_array_elements(s->'matches') WITH ORDINALITY a(x,ord)
 WHERE x IS DISTINCT FROM p_next->'matches'->((ord-1)::integer);
 IF oldm->>'status' IS DISTINCT FROM 'ready' OR oldm->>'round' IS DISTINCT FROM s->>'phase'
 THEN RAISE EXCEPTION 'invalid_match_change'; END IF;
 SELECT body INTO r FROM public.afp_kt_candidate_verified_results
 WHERE tournament_id=p_id AND match_id=(oldm->>'id')::uuid;
 IF NOT FOUND THEN RAISE EXCEPTION 'verified_receipt_required'; END IF;
 m=oldm||jsonb_build_object('status',CASE WHEN r->>'outcome'='draw' THEN 'draw' ELSE 'done' END,'winner',r->'winner','resultId',r->'resultId');
 ms=jsonb_set(s->'matches',ARRAY[i::text],m);
 IF r->>'outcome'='draw' THEN
  ms=ms||jsonb_build_array(public.afp_kt_candidate_ready(p_next->'matches'->jsonb_array_length(ms),oldm->>'round',(oldm->>'slot')::integer,oldm->'players',(oldm->>'attempt')::integer+1,ms));
 ELSIF oldm->>'round'='semifinal' THEN
  SELECT x->>'winner' INTO w0 FROM jsonb_array_elements(ms) a(x) WHERE x->>'round'='semifinal' AND x->>'slot'='0' AND x->>'status'='done';
  SELECT x->>'winner' INTO w1 FROM jsonb_array_elements(ms) a(x) WHERE x->>'round'='semifinal' AND x->>'slot'='1' AND x->>'status'='done';
  IF w0 IS NOT NULL AND w1 IS NOT NULL THEN
   ms=ms||jsonb_build_array(public.afp_kt_candidate_ready(p_next->'matches'->jsonb_array_length(ms),'final',0,jsonb_build_array(w0,w1),1,ms));
   expected=jsonb_set(expected,'{phase}','"final"');
  END IF;
 ELSE
  expected=jsonb_set(expected,'{phase}','"complete"');
  expected=jsonb_set(expected,'{champion}',r->'winner');
  expected=jsonb_set(expected,'{rewardIntent}',jsonb_build_object('id','kolosus:'||p_id::text,'account',r->'winner','kind','champion','status','pending_policy'));
 END IF;
 expected=jsonb_set(expected,'{matches}',ms);
 IF p_next IS DISTINCT FROM expected THEN RAISE EXCEPTION 'verified_transition_mismatch'; END IF;
 RETURN public.afp_kt_candidate_cas_internal(p_id,p_revision,p_next);
END $$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_cas(uuid,bigint,jsonb) FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_cas(uuid,bigint,jsonb) TO service_role;
COMMIT;
