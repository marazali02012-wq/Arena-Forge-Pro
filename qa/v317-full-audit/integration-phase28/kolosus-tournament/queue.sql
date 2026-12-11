-- Isolated queue discovery and terminal view lookup. Service role only.
-- Reuse bracket's CAS for roster mutation. One open queue is selected deterministically.
CREATE TABLE public.afp_kt_candidate_queue_pointer(
 singleton boolean PRIMARY KEY CHECK(singleton),
 tournament_id uuid NOT NULL REFERENCES public.afp_kt_candidate_state(id)
);
ALTER TABLE public.afp_kt_candidate_queue_pointer ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_kt_candidate_queue_pointer FROM PUBLIC,anon,authenticated,service_role;

CREATE FUNCTION public.afp_kt_candidate_queue(p_body jsonb) RETURNS uuid
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE chosen uuid;
BEGIN
 PERFORM pg_advisory_xact_lock(hashtextextended('afp:kt:queue:v1',0));
 SELECT q.tournament_id INTO chosen FROM public.afp_kt_candidate_queue_pointer q
 JOIN public.afp_kt_candidate_state s ON s.id=q.tournament_id
 WHERE q.singleton AND s.body->>'phase'='queue';
 IF chosen IS NOT NULL THEN RETURN chosen; END IF;
 IF NOT public.afp_kt_candidate_create(p_body) THEN RAISE EXCEPTION 'queue_id_conflict'; END IF;
 chosen=(p_body->>'id')::uuid;
 INSERT INTO public.afp_kt_candidate_queue_pointer(singleton,tournament_id) VALUES(true,chosen)
 ON CONFLICT(singleton) DO UPDATE SET tournament_id=EXCLUDED.tournament_id;
 RETURN chosen;
END $$;
-- Active membership is authoritative. Completed state lookup is only for
-- the previous tournament display; it never reserves a new slot.
CREATE FUNCTION public.afp_kt_candidate_last(p_account uuid) RETURNS jsonb
LANGUAGE sql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
 SELECT body FROM public.afp_kt_candidate_state
 WHERE body->>'phase'='complete' AND body->'players' @> jsonb_build_array(p_account::text)
 ORDER BY updated_at DESC,id DESC LIMIT 1
$$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_queue(jsonb),public.afp_kt_candidate_last(uuid) FROM PUBLIC,anon,authenticated;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_queue(jsonb),public.afp_kt_candidate_last(uuid) TO service_role;
