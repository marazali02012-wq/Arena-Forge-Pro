-- Isolated QA only. Requires afp_kt_verifier NOLOGIN role, distinct from relay.
-- Only a real independent combat verifier may write these receipts in production.
CREATE TABLE public.afp_kt_candidate_verified_results (
 match_id uuid PRIMARY KEY,
 tournament_id uuid NOT NULL REFERENCES public.afp_kt_candidate_state(id),
 result_id text NOT NULL UNIQUE CHECK (length(result_id) BETWEEN 1 AND 128),
 body jsonb NOT NULL CHECK(jsonb_typeof(body)='object'),
 created_at timestamptz NOT NULL DEFAULT now()
);
ALTER TABLE public.afp_kt_candidate_verified_results ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_kt_candidate_verified_results FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier;

CREATE FUNCTION public.afp_kt_candidate_verified_put(p_record jsonb) RETURNS boolean
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE t uuid; m uuid; s jsonb; slot jsonb; existing jsonb;
BEGIN
 IF p_record IS NULL OR p_record->'verified' IS DISTINCT FROM 'true'::jsonb
 OR p_record->'confirmed' IS DISTINCT FROM 'true'::jsonb
 OR p_record->>'kind' IS DISTINCT FROM 'server_verified'
 OR coalesce(p_record->'suspect','null'::jsonb)<>'null'::jsonb
 OR coalesce(length(p_record->>'resultId'),0) NOT BETWEEN 1 AND 128
 OR p_record->>'outcome' IS NULL OR p_record->>'outcome' NOT IN ('win','draw')
 OR jsonb_typeof(p_record->'players') IS DISTINCT FROM 'array'
 THEN RAISE EXCEPTION 'unverified_result'; END IF;
 t=(p_record->>'tournamentId')::uuid; m=(p_record->>'matchId')::uuid;
 SELECT body INTO s FROM public.afp_kt_candidate_state WHERE id=t FOR UPDATE;
 IF NOT FOUND THEN RAISE EXCEPTION 'unknown_tournament'; END IF;
 SELECT body INTO existing FROM public.afp_kt_candidate_verified_results WHERE match_id=m;
 IF FOUND THEN
  IF existing IS DISTINCT FROM p_record THEN RAISE EXCEPTION 'conflicting_result'; END IF;
  RETURN false;
 END IF;
 SELECT x INTO slot FROM jsonb_array_elements(s->'matches') a(x) WHERE x->>'id'=m::text;
 IF slot IS NULL OR slot->>'status' IS DISTINCT FROM 'ready' OR slot->>'round' IS DISTINCT FROM s->>'phase'
 THEN RAISE EXCEPTION 'wrong_match'; END IF;
 IF jsonb_array_length(p_record->'players')<>2 OR NOT ((p_record->'players') @> (slot->'players'))
 OR NOT ((slot->'players') @> (p_record->'players'))
 OR (p_record->>'outcome'='draw' AND p_record->'winner' IS DISTINCT FROM 'null'::jsonb)
 OR (p_record->>'outcome'='win' AND (p_record->>'winner' IS NULL OR NOT (slot->'players' ? (p_record->>'winner'))))
 THEN RAISE EXCEPTION 'wrong_players_or_winner'; END IF;
 INSERT INTO public.afp_kt_candidate_verified_results(match_id,tournament_id,result_id,body)
 VALUES(m,t,p_record->>'resultId',p_record);
 RETURN true;
END $$;

CREATE FUNCTION public.afp_kt_candidate_verified_get(p_result_id text) RETURNS jsonb
LANGUAGE sql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
 SELECT body FROM public.afp_kt_candidate_verified_results WHERE result_id=p_result_id
$$;
CREATE FUNCTION public.afp_kt_candidate_verified_pending() RETURNS jsonb
LANGUAGE sql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
 SELECT coalesce(jsonb_agg(q.body ORDER BY q.created_at,q.match_id),'[]'::jsonb)
 FROM (SELECT r.body,r.created_at,r.match_id FROM public.afp_kt_candidate_verified_results r
 JOIN public.afp_kt_candidate_state s ON s.id=r.tournament_id
 WHERE EXISTS(SELECT 1 FROM jsonb_array_elements(s.body->'matches') a(x)
 WHERE x->>'id'=r.match_id::text AND x->>'status'='ready' AND x->>'round'=s.body->>'phase')
 ORDER BY r.created_at,r.match_id LIMIT 32) q
$$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_verified_put(jsonb),public.afp_kt_candidate_verified_get(text),public.afp_kt_candidate_verified_pending() FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_verified_put(jsonb) TO afp_kt_verifier;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_verified_get(text),public.afp_kt_candidate_verified_pending() TO service_role;
