-- 1v1 journal (AFP_DUEL_JOURNAL=postgres), after duel/finish.sql. No application role access.
-- One row per running native duel; duel/host.cjs runs up to AFP_DUEL_MAX of them. An account is in one
-- running duel at most. Settlement stays in afp_native_finish (one result per room, ON CONFLICT), so a
-- replayed or repeated finish cannot pay twice.
BEGIN;
CREATE TABLE public.afp_running_duel (
 room uuid PRIMARY KEY, pin text NOT NULL, setup text NOT NULL,
 users uuid[] NOT NULL CHECK(cardinality(users)=2),
 seq integer NOT NULL DEFAULT 0 CHECK(seq BETWEEN 0 AND 36000),
 started_at timestamptz NOT NULL DEFAULT clock_timestamp(),
 digest text, commands jsonb NOT NULL DEFAULT '{}'::jsonb
);
ALTER TABLE public.afp_running_duel ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_running_duel FROM PUBLIC, anon, authenticated, service_role;

CREATE FUNCTION public.afp_journal_duel(p_op text, p_room uuid, p_seq integer, p_data text, p_hash text)
RETURNS jsonb LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog AS $$
DECLARE r public.afp_running_duel; s jsonb; f jsonb; v_users uuid[]; n int; winner int; rank_result jsonb;
BEGIN
 IF p_op='load' THEN
   RETURN coalesce((SELECT jsonb_agg(to_jsonb(t) ORDER BY t.room) FROM public.afp_running_duel t),'[]'::jsonb);
 END IF;
 IF p_op='open' THEN
   s:=p_data::jsonb;
   -- Referee pin plus engine suffixes (':vm-sim', ':rng2'); replay checks the exact value.
   IF p_hash IS NULL OR p_hash !~ '^35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b(:[a-z0-9-]{1,16}){0,4}$'
      OR p_seq IS DISTINCT FROM 0 OR octet_length(p_data)>850000
      OR s->>'mode' NOT IN ('arena','secret','dark','flag')
      OR jsonb_array_length(s->'users') IS DISTINCT FROM 2
      OR (SELECT count(DISTINCT u::uuid) FROM jsonb_array_elements_text(s->'users') u)<>2
      OR jsonb_array_length(s->'stage') IS DISTINCT FROM 2
      OR EXISTS (SELECT FROM public.afp_mode_matches WHERE server_room_id=p_room::text)
   THEN RAISE EXCEPTION 'invalid_room'; END IF;
   v_users:=ARRAY(SELECT jsonb_array_elements_text(s->'users')::uuid);
   -- Serialize opens: the account check and the row cap see every committed open.
   LOCK TABLE public.afp_running_duel IN SHARE ROW EXCLUSIVE MODE;
   IF EXISTS (SELECT FROM public.afp_running_duel t WHERE t.users && v_users) THEN RAISE EXCEPTION 'account_busy'; END IF;
   IF (SELECT count(*) FROM public.afp_running_duel)>=64 THEN RAISE EXCEPTION 'journal_full'; END IF;
   INSERT INTO public.afp_running_duel(room,pin,setup,users) VALUES(p_room,p_hash,p_data,v_users);
   RETURN '0'::jsonb;
 END IF;
 IF p_op='abort' THEN
   -- Cancel without result. Idempotent: a settled room has no row left.
   DELETE FROM public.afp_running_duel WHERE room=p_room;
   RETURN 'true'::jsonb;
 END IF;
 SELECT * INTO STRICT r FROM public.afp_running_duel WHERE room=p_room FOR UPDATE;
 IF r.seq IS DISTINCT FROM p_seq THEN RAISE EXCEPTION 'stale_journal'; END IF;
 IF p_op='step' THEN
   IF p_hash IS NULL OR p_hash !~ '^[a-f0-9]{64}$' OR octet_length(p_data)>2048
      OR (p_data IS NOT NULL AND jsonb_typeof(p_data::jsonb) IS DISTINCT FROM 'array')
   THEN RAISE EXCEPTION 'invalid_input'; END IF;
   IF p_data IS NULL THEN
     UPDATE public.afp_running_duel SET seq=seq+1,digest=p_hash WHERE room=p_room;
   ELSE
     UPDATE public.afp_running_duel SET seq=seq+1,digest=p_hash,
       commands=commands||jsonb_build_object(seq::text,p_data::jsonb) WHERE room=p_room;
   END IF;
   RETURN to_jsonb(r.seq+1);
 END IF;
 IF p_op='finish' AND r.seq>0 AND r.digest=p_hash THEN
   s:=r.setup::jsonb;f:=p_data::jsonb;
   v_users:=ARRAY(SELECT jsonb_array_elements_text(s->'users')::uuid);
   n:=public.afp_native_finish(p_room,s->>'mode',v_users,(f->>'winner')::int,
     ARRAY(SELECT jsonb_array_elements_text(s->'stage')::int),
     ARRAY[(f->'captures'->>0)::int,(f->'captures'->>1)::int]);
   -- The existing trophy authority owns the award and anti-farm rules.
   -- Journal steps and the DB clock jointly bound eligible duration.
   IF s->>'mode'='arena' THEN
     winner:=(f->>'winner')::int;
     rank_result:=public.afp_trophy_settle(p_room::text,
       v_users[CASE WHEN winner=2 THEN 2 ELSE 1 END],
       v_users[CASE WHEN winner=2 THEN 1 ELSE 2 END],winner=0,
       r.started_at,least(clock_timestamp(),r.started_at+r.seq*interval '100 milliseconds'));
     IF rank_result->'ok' IS DISTINCT FROM 'true'::jsonb
       AND coalesce(rank_result->>'reason','') NOT IN ('sure_gecersiz','eslesme_araligi_disi','ayni_rakip_siniri')
     THEN RAISE EXCEPTION 'native_rank_settlement_failed'; END IF;
   END IF;
   DELETE FROM public.afp_running_duel WHERE room=p_room;
   RETURN to_jsonb(n);
 END IF;
 RAISE EXCEPTION 'invalid_operation';
END $$;
REVOKE ALL ON FUNCTION public.afp_journal_duel(text,uuid,integer,text,text) FROM PUBLIC,anon,authenticated;
GRANT EXECUTE ON FUNCTION public.afp_journal_duel(text,uuid,integer,text,text) TO service_role;
COMMIT;
