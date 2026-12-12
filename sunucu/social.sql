-- Preserve the existing moderation, retention and rate rules. Abort on schema drift.
BEGIN;
DO $migration$
DECLARE signature regprocedure; original text; marker text;
BEGIN
 FOREACH signature IN ARRAY ARRAY['public.afp_world_send(text,text)'::regprocedure,
   'public.afp_dm_send(uuid,text)'::regprocedure] LOOP
   original:=pg_get_functiondef(signature);
   marker:='me := public.afp__require_player(true);';
   IF position('afp:send:' in original)>0 THEN CONTINUE; END IF;
   IF position(marker in original)=0 THEN RAISE EXCEPTION 'unexpected sender function'; END IF;
   EXECUTE replace(original,marker,marker||$body$
    perform pg_advisory_xact_lock(hashtextextended('afp:send:'||me.user_id::text,0));$body$);
 END LOOP;
 original:=pg_get_functiondef('public.afp_friend_respond(uuid,boolean)'::regprocedure);
 IF position('afp:friends:' in original)=0 THEN
   marker:='select * into f from public.afp_friendships';
   IF position(marker in original)=0 OR position('and requester = p_user;' in original)=0
   THEN RAISE EXCEPTION 'unexpected friendship function'; END IF;
   original:=replace(original,marker,$body$
     perform pg_advisory_xact_lock(hashtextextended('afp:friends:'||v_lo::text,0));
     perform pg_advisory_xact_lock(hashtextextended('afp:friends:'||v_hi::text,0));
     if p_accept and exists(select from public.afp_blocks where
       (blocker=v_lo and blocked=v_hi) or (blocker=v_hi and blocked=v_lo))
       then raise exception 'AFP_UNAVAILABLE'; end if;
     if p_accept and (select count(*) from public.afp_friendships where status='accepted'
       and p_user in (user_lo,user_hi))>=100 then raise exception 'AFP_FRIEND_LIMIT'; end if;
   $body$||marker);
   EXECUTE replace(original,'and requester = p_user;','and requester = p_user for update;');
 END IF;
END $migration$;

CREATE OR REPLACE FUNCTION public.afp_dm_fetch(p_with uuid,p_after bigint DEFAULT 0,p_limit integer DEFAULT 50)
RETURNS jsonb LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog AS $$
DECLARE me uuid:=auth.uid(); messages jsonb;
BEGIN
 IF me IS NULL THEN RAISE EXCEPTION 'AFP_AUTH'; END IF;
 IF NOT EXISTS(SELECT FROM public.afp_friendships WHERE user_lo=least(me,p_with)
   AND user_hi=greatest(me,p_with) AND status='accepted')
 OR EXISTS(SELECT FROM public.afp_blocks WHERE (blocker=me AND blocked=p_with)
   OR (blocker=p_with AND blocked=me)) THEN RAISE EXCEPTION 'AFP_UNAVAILABLE'; END IF;
 SELECT coalesce(jsonb_agg(jsonb_build_object('id',id,'mine',sender=me,'body',body,'created_at',created_at)
   ORDER BY id),'[]') INTO messages FROM (
   SELECT id,sender,body,created_at FROM public.afp_direct_messages
   WHERE ((sender=me AND recipient=p_with) OR (sender=p_with AND recipient=me))
     AND id>greatest(coalesce(p_after,0),0)
   ORDER BY CASE WHEN p_after>0 THEN id END ASC,id DESC LIMIT greatest(1,least(100,coalesce(p_limit,50)))
 ) page;
 UPDATE public.afp_direct_messages SET read_at=now() WHERE recipient=me AND sender=p_with
   AND read_at IS NULL AND id IN (SELECT (m->>'id')::bigint FROM jsonb_array_elements(messages) m);
 RETURN messages;
END $$;
REVOKE ALL ON FUNCTION public.afp_dm_fetch(uuid,bigint,integer) FROM PUBLIC,anon;
GRANT EXECUTE ON FUNCTION public.afp_dm_fetch(uuid,bigint,integer) TO authenticated;
COMMIT;
