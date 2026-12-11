-- QA only: exact canonical inputs for the separate verifier role.
BEGIN;
CREATE FUNCTION public.afp_kt_candidate_verifier_inputs(p_match uuid) RETURNS jsonb
LANGUAGE sql STABLE SECURITY DEFINER SET search_path=pg_catalog,public AS $$
 SELECT jsonb_build_object('journalRaw',j.body::text,'journalHash',j.journal_hash,
 'profileRaw',p.body::text,'profileHash',p.snapshot_hash)
 FROM public.afp_kt_candidate_journals j JOIN public.afp_kt_candidate_start_profiles p
 ON p.match_id=j.match_id AND p.tournament_id=j.tournament_id
 AND p.record_id::text=(j.body->'header'->>'recordId')
 WHERE j.match_id=p_match AND j.body->'issues'='[]'::jsonb
 AND j.body->'terminal'->>'kind'='consensus' AND j.body->'terminal'->>'reason'='objective'
$$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_verifier_inputs(uuid) FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_verifier_inputs(uuid) TO afp_kt_verifier;
CREATE FUNCTION public.afp_kt_candidate_require_profile_receipt() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE p text;
BEGIN
 SELECT s.snapshot_hash INTO p FROM public.afp_kt_candidate_start_profiles s
 JOIN public.afp_kt_candidate_journals j ON j.match_id=s.match_id AND j.tournament_id=s.tournament_id
 AND s.record_id::text=(j.body->'header'->>'recordId')
 WHERE s.match_id=NEW.match_id AND s.tournament_id=NEW.tournament_id;
 IF NOT FOUND OR NEW.body->>'profileHash' IS DISTINCT FROM p
 THEN RAISE EXCEPTION 'trusted_profile_binding_required'; END IF;
 RETURN NEW;
END $$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_require_profile_receipt() FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;
CREATE TRIGGER afp_kt_candidate_verified_profile_required BEFORE INSERT ON public.afp_kt_candidate_verified_results FOR EACH ROW EXECUTE FUNCTION public.afp_kt_candidate_require_profile_receipt();
COMMIT;
