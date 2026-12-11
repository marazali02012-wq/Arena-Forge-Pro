-- Isolated candidate only. Existing authority table is NOT populated from client saves.
BEGIN;
CREATE TABLE public.afp_kt_candidate_start_profiles(
 match_id uuid PRIMARY KEY REFERENCES public.afp_kt_candidate_room_claims(match_id),
 tournament_id uuid NOT NULL REFERENCES public.afp_kt_candidate_state(id),
 record_id uuid NOT NULL,
 body jsonb NOT NULL,
 snapshot_hash text NOT NULL,
 captured_at timestamptz NOT NULL DEFAULT clock_timestamp()
);
ALTER TABLE public.afp_kt_candidate_start_profiles ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_kt_candidate_start_profiles FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;
CREATE FUNCTION public.afp_kt_candidate_capture_profiles(p_match uuid,p_tournament uuid,p_record uuid)
RETURNS text LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE s jsonb; slot jsonb; v jsonb; roster jsonb; n integer; distinct_seats integer; digest text; old_t uuid; old_r uuid;
BEGIN
 SELECT body INTO s FROM public.afp_kt_candidate_state WHERE id=p_tournament FOR UPDATE;
 IF NOT FOUND THEN RAISE EXCEPTION 'profile_unknown_tournament'; END IF;
 SELECT snapshot_hash,tournament_id,record_id INTO digest,old_t,old_r FROM public.afp_kt_candidate_start_profiles WHERE match_id=p_match;
 IF FOUND THEN
  IF old_t<>p_tournament OR old_r<>p_record THEN RAISE EXCEPTION 'profile_snapshot_conflict'; END IF;
  RETURN digest;
 END IF;
 SELECT x INTO slot FROM jsonb_array_elements(s->'matches') a(x) WHERE x->>'id'=p_match::text;
 IF slot IS NULL OR slot->>'status' IS DISTINCT FROM 'ready' OR slot->>'round' IS DISTINCT FROM s->>'phase'
 OR NOT EXISTS(SELECT 1 FROM public.afp_kt_candidate_room_claims WHERE match_id=p_match AND tournament_id=p_tournament)
 THEN RAISE EXCEPTION 'profile_wrong_match'; END IF;
 -- Must be captured before the relay marks the match started.
 PERFORM 1 FROM public.afp_mode_matches WHERE id=p_record AND server_room_id=p_match::text AND mode_id='colossus' AND status='matched' AND started_at IS NULL FOR UPDATE;
 IF NOT FOUND THEN RAISE EXCEPTION 'profile_capture_not_before_start'; END IF;
 SELECT count(*),count(DISTINCT mp.seat) FILTER(WHERE mp.seat IN(1,2)),coalesce(jsonb_agg(mp.user_id::text ORDER BY mp.seat),'[]'::jsonb)
 INTO n,distinct_seats,roster FROM public.afp_mode_match_players mp WHERE mp.match_id=p_record;
 IF n<>2 OR distinct_seats<>2 OR NOT (roster @> (slot->'players')) OR NOT ((slot->'players') @> roster)
 THEN RAISE EXCEPTION 'profile_wrong_roster'; END IF;
 SELECT coalesce(jsonb_agg(jsonb_build_object('seat',mp.seat,'userId',mp.user_id,'revision',p.revision,'profile',p.profile,'profileSha256',p.profile_sha256,'source',p.source) ORDER BY mp.seat),'[]'::jsonb)
 INTO v FROM public.afp_mode_match_players mp JOIN public.afp_server_combat_profiles p ON p.user_id=mp.user_id
 WHERE mp.match_id=p_record AND p.source='server_progression_v1' AND p.revision>0
 AND p.issued_at<=clock_timestamp() AND p.profile_sha256=encode(sha256(convert_to(p.profile,'UTF8')),'hex');
 IF jsonb_array_length(v)<>2 THEN RAISE EXCEPTION 'trusted_profile_missing'; END IF;
 -- Do not interpret or upgrade opaque profile content here.
 v=jsonb_build_object('matchId',p_match,'tournamentId',p_tournament,'recordId',p_record,'players',v);
 digest=encode(sha256(convert_to(v::text,'UTF8')),'hex');
 INSERT INTO public.afp_kt_candidate_start_profiles(match_id,tournament_id,record_id,body,snapshot_hash)
 VALUES(p_match,p_tournament,p_record,v,digest) RETURNING snapshot_hash INTO digest;
 RETURN digest;
END $$;
CREATE FUNCTION public.afp_kt_candidate_start_profiles_get(p_match uuid) RETURNS jsonb
LANGUAGE sql STABLE SECURITY DEFINER SET search_path=pg_catalog,public AS $$
 SELECT jsonb_build_object('body',body,'snapshotHash',snapshot_hash) FROM public.afp_kt_candidate_start_profiles WHERE match_id=p_match
$$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_capture_profiles(uuid,uuid,uuid),public.afp_kt_candidate_start_profiles_get(uuid) FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_capture_profiles(uuid,uuid,uuid) TO service_role;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_start_profiles_get(uuid) TO afp_kt_verifier;
COMMIT;
