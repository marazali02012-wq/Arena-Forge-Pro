-- QA only. A dedicated verifier claims completed replays, without relay credentials.
BEGIN;

CREATE TABLE IF NOT EXISTS public.afp_kt_candidate_verifier_leases (
 match_id uuid PRIMARY KEY REFERENCES public.afp_kt_candidate_journals(match_id),
 retry_at timestamptz NOT NULL
);
ALTER TABLE public.afp_kt_candidate_verifier_leases ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_kt_candidate_verifier_leases
 FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery,afp_kt_progression_writer;

CREATE OR REPLACE FUNCTION public.afp_kt_candidate_claim_verification_pair(p_ally_sha256 text,p_enemy_sha256 text) RETURNS uuid
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE v_match uuid;
BEGIN
 IF p_ally_sha256 IS NULL OR p_ally_sha256 !~ '^[0-9a-f]{64}$'
 OR p_enemy_sha256 IS NULL OR p_enemy_sha256 !~ '^[0-9a-f]{64}$' THEN
  RAISE EXCEPTION 'approved_starter_required';
 END IF;

 SELECT j.match_id INTO v_match
 FROM public.afp_kt_candidate_journals j
 JOIN public.afp_kt_candidate_start_profiles p
  ON p.match_id=j.match_id AND p.tournament_id=j.tournament_id
  AND p.record_id::text=j.body->'header'->>'recordId'
 JOIN public.afp_mode_matches m ON m.id=p.record_id AND m.server_room_id=j.match_id::text
 JOIN public.afp_kt_candidate_state s ON s.id=j.tournament_id
 WHERE m.mode_id='colossus' AND m.status='finished'
 AND m.finished_at BETWEEN m.started_at AND clock_timestamp()
 AND j.body->'issues'='[]'::jsonb
 AND j.body->'terminal'->>'kind'='consensus' AND j.body->'terminal'->>'reason'='objective'
 AND p.body->'players'->0->>'profileSha256'=p_ally_sha256
 AND p.body->'players'->1->>'profileSha256'=p_enemy_sha256
 AND EXISTS(SELECT 1 FROM jsonb_array_elements(s.body->'matches') AS slot(body)
            WHERE slot.body->>'id'=j.match_id::text AND slot.body->>'status'='ready'
            AND slot.body->>'round'=s.body->>'phase')
 AND NOT EXISTS(SELECT 1 FROM public.afp_kt_candidate_verified_results r WHERE r.match_id=j.match_id)
 AND NOT EXISTS(SELECT 1 FROM public.afp_kt_candidate_verifier_leases l
                WHERE l.match_id=j.match_id AND l.retry_at>clock_timestamp())
 ORDER BY j.created_at,j.match_id
 LIMIT 1 FOR UPDATE OF j SKIP LOCKED;

 IF NOT FOUND THEN RETURN NULL; END IF;

 -- Longer than the bounded two-minute browser subprocess. Crashed or failed
 -- workers leave a durable cooldown and do not block other eligible matches.
 INSERT INTO public.afp_kt_candidate_verifier_leases AS l(match_id,retry_at)
 VALUES(v_match,clock_timestamp()+interval '3 minutes')
 ON CONFLICT (match_id) DO UPDATE SET retry_at=EXCLUDED.retry_at
 WHERE l.retry_at<=clock_timestamp()
 RETURNING match_id INTO v_match;
 RETURN v_match;
END $$;

CREATE OR REPLACE FUNCTION public.afp_kt_candidate_claim_verification(p_starter_sha256 text) RETURNS uuid
LANGUAGE sql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
 SELECT public.afp_kt_candidate_claim_verification_pair(p_starter_sha256,p_starter_sha256)
$$;

REVOKE ALL ON FUNCTION public.afp_kt_candidate_claim_verification(text),
 public.afp_kt_candidate_claim_verification_pair(text,text)
 FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery,afp_kt_progression_writer;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_claim_verification(text),
 public.afp_kt_candidate_claim_verification_pair(text,text) TO afp_kt_verifier;
COMMIT;
