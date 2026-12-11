-- Isolated manual reconciliation only. Recovery operator MUST establish that
-- the old room has stopped and cannot resume. Never call on timeout alone.
-- Original claim remains immutable; replacement gets a different room ID.
CREATE FUNCTION public.afp_kt_candidate_recover_room(
 p_tournament uuid,p_old_match uuid,p_new_match uuid,p_reason text)
RETURNS boolean LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE s jsonb; old_slot jsonb; ix integer; replacement jsonb; rev bigint;
BEGIN
 IF p_new_match IS NULL OR p_old_match IS NULL OR p_new_match=p_old_match OR
 p_reason IS NULL OR p_reason NOT IN ('confirmed_server_shutdown','confirmed_room_aborted')
 THEN RAISE EXCEPTION 'invalid_recovery'; END IF;
 SELECT body,revision INTO s,rev FROM public.afp_kt_candidate_state WHERE id=p_tournament FOR UPDATE;
 IF NOT FOUND THEN RAISE EXCEPTION 'unknown_tournament'; END IF;
 SELECT x,(ord-1)::integer INTO old_slot,ix FROM jsonb_array_elements(s->'matches') WITH ORDINALITY a(x,ord)
 WHERE x->>'id'=p_old_match::text;
 IF old_slot IS NULL THEN RAISE EXCEPTION 'wrong_match'; END IF;
 IF old_slot->>'status'='aborted' THEN
  IF old_slot->>'replacementId'=p_new_match::text AND old_slot->>'recoveryReason'=p_reason THEN RETURN false; END IF;
  RAISE EXCEPTION 'conflicting_recovery';
 END IF;
 IF old_slot->>'status' IS DISTINCT FROM 'ready' OR old_slot->>'round' IS DISTINCT FROM s->>'phase'
 THEN RAISE EXCEPTION 'wrong_match'; END IF;
 IF NOT EXISTS(SELECT 1 FROM public.afp_kt_candidate_room_claims WHERE match_id=p_old_match AND tournament_id=p_tournament)
 THEN RAISE EXCEPTION 'room_not_claimed'; END IF;
 IF EXISTS(SELECT 1 FROM public.afp_kt_candidate_verified_results WHERE match_id=p_old_match)
 THEN RAISE EXCEPTION 'verified_result_exists'; END IF;
 IF EXISTS(SELECT 1 FROM jsonb_array_elements(s->'matches') a(x) WHERE x->>'id'=p_new_match::text)
 OR EXISTS(SELECT 1 FROM public.afp_kt_candidate_room_claims WHERE match_id=p_new_match)
 THEN RAISE EXCEPTION 'replacement_id_exists'; END IF;
 replacement=jsonb_build_object('id',p_new_match::text,'round',old_slot->>'round','slot',old_slot->'slot',
 'players',old_slot->'players','attempt',(old_slot->>'attempt')::integer+1,'status','ready','winner',null,'resultId',null);
 s=jsonb_set(s,ARRAY['matches',ix::text],old_slot||jsonb_build_object('status','aborted','replacementId',p_new_match::text,'recoveryReason',p_reason));
 s=jsonb_set(s,'{matches}',(s->'matches')||jsonb_build_array(replacement));
 s=jsonb_set(s,'{revision}',to_jsonb(rev+1));
 UPDATE public.afp_kt_candidate_state SET body=s,revision=rev+1,updated_at=now() WHERE id=p_tournament;
 RETURN true;
END $$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_recover_room(uuid,uuid,uuid,text) FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_recover_room(uuid,uuid,uuid,text) TO afp_kt_recovery;
