-- Isolated QA: immutable sealed server-observed journal, not independent combat.
BEGIN;
CREATE TABLE public.afp_kt_candidate_journals(
 match_id uuid PRIMARY KEY REFERENCES public.afp_kt_candidate_room_claims(match_id),
 tournament_id uuid NOT NULL REFERENCES public.afp_kt_candidate_state(id),
 body jsonb NOT NULL,
 journal_hash text NOT NULL CHECK(journal_hash ~ '^[0-9a-f]{64}$'),
 created_at timestamptz NOT NULL DEFAULT now()
);
ALTER TABLE public.afp_kt_candidate_journals ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_kt_candidate_journals FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;

CREATE FUNCTION public.afp_kt_candidate_journal_put(p_body jsonb) RETURNS text
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE h jsonb; t jsonb; m uuid; tid uuid; rid uuid; s jsonb; slot jsonb; old jsonb; digest text;
 r jsonb; seq bigint:=0; seat integer; stamp bigint; start_ms bigint; end_ms bigint; last_ms bigint;
 players jsonb; roster jsonb; db_roster jsonb; n integer; db_seats integer; cseq bigint[]:=ARRAY[0::bigint,0::bigint]; net jsonb; ns bigint;
BEGIN
 IF p_body IS NULL OR jsonb_typeof(p_body) IS DISTINCT FROM 'object' OR octet_length(p_body::text)>4000000
 OR p_body->'verified' IS DISTINCT FROM 'false'::jsonb OR p_body->>'scope' IS DISTINCT FROM 'server_observed_peer_relay'
 OR jsonb_typeof(p_body->'actions') IS DISTINCT FROM 'array' OR jsonb_typeof(p_body->'issues') IS DISTINCT FROM 'array'
 THEN RAISE EXCEPTION 'invalid_journal'; END IF;
 h=p_body->'header';t=p_body->'terminal';players=h->'players';
 IF h->'version' IS DISTINCT FROM '1'::jsonb OR h->>'mode' IS DISTINCT FROM 'colossus'
 OR jsonb_typeof(h->'seed') IS DISTINCT FROM 'number' OR jsonb_typeof(h->'startAt') IS DISTINCT FROM 'number'
 OR jsonb_typeof(t->'endedAt') IS DISTINCT FROM 'number' OR jsonb_typeof(players) IS DISTINCT FROM 'array'
 THEN RAISE EXCEPTION 'invalid_journal_header'; END IF;
 m=(h->>'matchId')::uuid;tid=(h->>'tournamentId')::uuid;rid=(h->>'recordId')::uuid;
 start_ms=(h->>'startAt')::bigint;end_ms=(t->>'endedAt')::bigint;last_ms=start_ms;
 IF m IS NULL OR tid IS NULL OR rid IS NULL OR (h->>'seed')::bigint NOT BETWEEN 1 AND 4294967295
 OR start_ms<=0 OR end_ms<start_ms OR jsonb_array_length(players)<>2
 OR players->0->'seat' IS DISTINCT FROM '1'::jsonb OR players->1->'seat' IS DISTINCT FROM '2'::jsonb
 OR jsonb_array_length(p_body->'actions')>4608 THEN RAISE EXCEPTION 'invalid_journal_header'; END IF;
 SELECT body INTO s FROM public.afp_kt_candidate_state WHERE id=tid FOR UPDATE;
 IF NOT FOUND THEN RAISE EXCEPTION 'unknown_tournament'; END IF;
 SELECT body,journal_hash INTO old,digest FROM public.afp_kt_candidate_journals WHERE match_id=m;
 IF FOUND THEN
  IF old IS DISTINCT FROM p_body THEN RAISE EXCEPTION 'conflicting_journal'; END IF;
  RETURN digest;
 END IF;
 SELECT x INTO slot FROM jsonb_array_elements(s->'matches') a(x) WHERE x->>'id'=m::text;
 IF slot IS NULL OR slot->>'status' IS DISTINCT FROM 'ready' OR slot->>'round' IS DISTINCT FROM s->>'phase'
 OR NOT EXISTS(SELECT 1 FROM public.afp_kt_candidate_room_claims WHERE match_id=m AND tournament_id=tid)
 THEN RAISE EXCEPTION 'journal_wrong_match'; END IF;
 IF NOT EXISTS(SELECT 1 FROM public.afp_mode_matches WHERE id=rid AND server_room_id=m::text AND mode_id='colossus'
 AND status IN('started','finished') AND started_at IS NOT NULL AND isfinite(started_at) AND started_at<=clock_timestamp())
 THEN RAISE EXCEPTION 'journal_match_not_started'; END IF;
 roster=jsonb_build_array(players->0->'userId',players->1->'userId');
 SELECT count(*),count(DISTINCT mp.seat) FILTER(WHERE mp.seat IN(1,2)),coalesce(jsonb_agg(mp.user_id::text ORDER BY mp.seat),'[]'::jsonb)
 INTO n,db_seats,db_roster FROM public.afp_mode_match_players mp WHERE mp.match_id=rid;
 IF n<>2 OR db_seats<>2 OR roster IS DISTINCT FROM db_roster OR NOT (roster @> (slot->'players')) OR NOT ((slot->'players') @> roster)
 THEN RAISE EXCEPTION 'journal_wrong_roster'; END IF;
 FOR r IN SELECT value FROM jsonb_array_elements(p_body->'actions') LOOP
  seq=seq+1;
  IF r->'seq' IS DISTINCT FROM to_jsonb(seq) OR jsonb_typeof(r->'seat') IS DISTINCT FROM 'number'
  OR jsonb_typeof(r->'receivedAt') IS DISTINCT FROM 'number' OR jsonb_typeof(r->'payload') IS DISTINCT FROM 'object'
  OR coalesce(r->>'actionType','') NOT IN('playCard','castAbility','moveCommander','concede')
  THEN RAISE EXCEPTION 'journal_invalid_action'; END IF;
  seat=(r->>'seat')::integer;stamp=(r->>'receivedAt')::bigint;
  IF seat NOT IN(1,2) OR stamp<0 THEN RAISE EXCEPTION 'journal_invalid_action'; END IF;
  -- Unclean journals may be retained for diagnostics, but are never eligible for receipts.
  IF p_body->'issues'='[]'::jsonb THEN
   IF stamp<last_ms OR stamp>end_ms THEN RAISE EXCEPTION 'journal_invalid_clock'; END IF;
   net=r->'payload'->'_net';ns=cseq[seat]+1;
   IF net->>'matchId' IS DISTINCT FROM m::text OR net->>'userId' IS DISTINCT FROM (players->(seat-1)->>'userId')
   OR net->'seat' IS DISTINCT FROM to_jsonb(seat) OR net->'seq' IS DISTINCT FROM to_jsonb(ns)
   THEN RAISE EXCEPTION 'journal_invalid_client_sequence'; END IF;
   cseq[seat]=ns;
  END IF;
  last_ms=stamp;
 END LOOP;
 digest=encode(sha256(convert_to(p_body::text,'UTF8')),'hex');
 INSERT INTO public.afp_kt_candidate_journals(match_id,tournament_id,body,journal_hash) VALUES(m,tid,p_body,digest);
 RETURN digest;
END $$;
CREATE FUNCTION public.afp_kt_candidate_journal_get(p_match uuid) RETURNS jsonb
LANGUAGE sql STABLE SECURITY DEFINER SET search_path=pg_catalog,public AS $$
 SELECT jsonb_build_object('body',body,'journalHash',journal_hash) FROM public.afp_kt_candidate_journals WHERE match_id=p_match
$$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_journal_put(jsonb),public.afp_kt_candidate_journal_get(uuid) FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_journal_put(jsonb) TO service_role;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_journal_get(uuid) TO afp_kt_verifier;
CREATE FUNCTION public.afp_kt_candidate_require_journal_receipt() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE j jsonb; digest text;
BEGIN
 SELECT body,journal_hash INTO j,digest FROM public.afp_kt_candidate_journals WHERE match_id=NEW.match_id AND tournament_id=NEW.tournament_id;
 IF NOT FOUND OR j->'issues' IS DISTINCT FROM '[]'::jsonb OR j->'terminal'->>'kind' IS DISTINCT FROM 'consensus'
 OR j->'terminal'->>'reason' IS DISTINCT FROM 'objective'
 OR NEW.body->>'journalHash' IS DISTINCT FROM digest
 THEN RAISE EXCEPTION 'complete_journal_required'; END IF;
 -- A trusted independent verifier must compute the actual outcome itself.
 -- Journal hash binds its receipt to the input, never promotes the peer winner.
 RETURN NEW;
END $$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_require_journal_receipt() FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;
CREATE TRIGGER afp_kt_candidate_verified_journal_required BEFORE INSERT ON public.afp_kt_candidate_verified_results FOR EACH ROW EXECUTE FUNCTION public.afp_kt_candidate_require_journal_receipt();
COMMIT;
