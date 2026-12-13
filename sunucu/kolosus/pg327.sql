-- Optional single-host RC327 journal, after afp_four_result. No application role access.
BEGIN;
CREATE TABLE public.afp_running_four (
 slot boolean PRIMARY KEY DEFAULT true CHECK(slot),
 room uuid NOT NULL UNIQUE, pin text NOT NULL, setup text NOT NULL,
 seq integer NOT NULL DEFAULT 0 CHECK(seq BETWEEN 0 AND 36000),
 digest text, commands jsonb NOT NULL DEFAULT '{}'::jsonb
);
ALTER TABLE public.afp_running_four ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_running_four FROM PUBLIC, anon, authenticated, service_role;

CREATE FUNCTION public.afp_journal_four(p_op text, p_room uuid, p_seq integer, p_data text, p_hash text)
RETURNS jsonb LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog AS $$
DECLARE r public.afp_running_four; users uuid[]; result boolean;
BEGIN
 IF p_op='load' THEN
   RETURN coalesce((SELECT jsonb_agg(to_jsonb(t)) FROM public.afp_running_four t),'[]'::jsonb);
 END IF;
 IF p_op='open' THEN
   IF p_hash IS NULL OR p_hash !~ '^35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b(:vm-sim)?(:rng2)?$'
      OR p_seq IS DISTINCT FROM 0 OR octet_length(p_data)>850000
      OR jsonb_array_length(p_data::jsonb->'users') IS DISTINCT FROM 4
      OR (SELECT count(DISTINCT u::uuid) FROM jsonb_array_elements_text(p_data::jsonb->'users') u)<>4
      OR EXISTS (SELECT FROM public.afp_mode_matches WHERE server_room_id=p_room::text)
   THEN RAISE EXCEPTION 'invalid_room'; END IF;
   INSERT INTO public.afp_running_four(room,pin,setup) VALUES(p_room,p_hash,p_data);
   RETURN '0'::jsonb;
 END IF;
 SELECT * INTO STRICT r FROM public.afp_running_four WHERE room=p_room FOR UPDATE;
 IF r.seq IS DISTINCT FROM p_seq THEN RAISE EXCEPTION 'stale_journal'; END IF;
 IF p_op='step' THEN
   IF p_hash IS NULL OR p_hash !~ '^[a-f0-9]{64}$' OR octet_length(p_data)>1024
      OR (p_data IS NOT NULL AND jsonb_array_length(p_data::jsonb) IS DISTINCT FROM 3)
   THEN RAISE EXCEPTION 'invalid_input'; END IF;
   IF p_data IS NULL THEN
     UPDATE public.afp_running_four SET seq=seq+1,digest=p_hash WHERE room=p_room;
   ELSE
     UPDATE public.afp_running_four SET seq=seq+1,digest=p_hash,
       commands=commands||jsonb_build_object(seq::text,p_data) WHERE room=p_room;
   END IF;
   RETURN to_jsonb(r.seq+1);
 END IF;
 IF p_op='finish' AND r.seq>0 AND r.digest=p_hash THEN
   users:=ARRAY(SELECT jsonb_array_elements_text(r.setup::jsonb->'users')::uuid);
   result:=public.afp_four_result(p_room,users,p_data);
   DELETE FROM public.afp_running_four WHERE room=p_room;
   RETURN to_jsonb(result);
 END IF;
 RAISE EXCEPTION 'invalid_operation';
END $$;
REVOKE ALL ON FUNCTION public.afp_journal_four(text,uuid,integer,text,text) FROM PUBLIC,anon,authenticated;
GRANT EXECUTE ON FUNCTION public.afp_journal_four(text,uuid,integer,text,text) TO service_role;
COMMIT;
