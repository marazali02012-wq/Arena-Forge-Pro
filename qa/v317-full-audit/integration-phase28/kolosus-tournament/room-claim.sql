-- QA-only durable room-opening claim. Never release an uncertain claim blindly.
CREATE TABLE public.afp_kt_candidate_room_claims (
 match_id uuid PRIMARY KEY,
 tournament_id uuid NOT NULL REFERENCES public.afp_kt_candidate_state(id),
 claimed_at timestamptz NOT NULL DEFAULT now()
);
ALTER TABLE public.afp_kt_candidate_room_claims ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_kt_candidate_room_claims FROM PUBLIC,anon,authenticated,service_role;
CREATE FUNCTION public.afp_kt_candidate_claim_room(p_tournament uuid,p_match uuid,p_players jsonb)
RETURNS boolean LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE s jsonb; slot jsonb;
BEGIN
 SELECT body INTO s FROM public.afp_kt_candidate_state WHERE id=p_tournament FOR UPDATE;
 IF NOT FOUND THEN RAISE EXCEPTION 'unknown_tournament'; END IF;
 SELECT x INTO slot FROM jsonb_array_elements(s->'matches') a(x) WHERE x->>'id'=p_match::text;
 IF slot IS NULL OR slot->>'status' IS DISTINCT FROM 'ready' OR slot->>'round' IS DISTINCT FROM s->>'phase'
 THEN RAISE EXCEPTION 'wrong_match'; END IF;
 IF jsonb_typeof(p_players) IS DISTINCT FROM 'array' THEN RAISE EXCEPTION 'wrong_players'; END IF;
 IF jsonb_array_length(p_players)<>2 OR NOT (p_players @> (slot->'players')) OR NOT ((slot->'players') @> p_players)
 THEN RAISE EXCEPTION 'wrong_players'; END IF;
 INSERT INTO public.afp_kt_candidate_room_claims(match_id,tournament_id) VALUES(p_match,p_tournament)
 ON CONFLICT(match_id) DO NOTHING;
 RETURN FOUND;
END $$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_claim_room(uuid,uuid,jsonb) FROM PUBLIC,anon,authenticated,service_role;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_claim_room(uuid,uuid,jsonb) TO service_role;
