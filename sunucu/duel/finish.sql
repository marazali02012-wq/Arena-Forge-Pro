-- Private backend only. One room, one immutable referee decision and one ledger update per participant.
BEGIN;
CREATE FUNCTION public.afp_native_finish(p_room uuid,p_mode text,p_users uuid[],p_winner int,p_stage int[],p_captures int[])
RETURNS int LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog AS $$
DECLARE mid uuid; facts jsonb; stages jsonb; caps jsonb; n int:=cardinality(p_users);
BEGIN
 IF p_room IS NULL OR p_mode IS NULL OR p_mode NOT IN ('arena','secret','dark','flag','campaign','sky','colossus','boss','tower')
 OR n IS NULL OR n NOT IN (1,2) OR (n=2 AND p_mode NOT IN ('arena','secret','dark','flag'))
 OR array_dims(p_users) IS DISTINCT FROM ('[1:'||n||']')
 OR (SELECT count(DISTINCT u) FROM unnest(p_users) u)<>n
 OR p_winner IS NULL OR p_winner NOT BETWEEN 0 AND 2
 OR array_dims(p_stage) IS DISTINCT FROM array_dims(p_users)
 OR array_dims(p_captures) IS DISTINCT FROM array_dims(p_users)
 OR EXISTS(SELECT FROM unnest(p_stage||p_captures) v WHERE v IS NULL OR v<0)
 THEN RAISE EXCEPTION 'invalid_native_finish'; END IF;
 SELECT jsonb_object_agg(i,p_stage[i]),jsonb_object_agg(i,p_captures[i]) INTO stages,caps FROM generate_series(1,n) i;
 facts:=jsonb_build_object('kind','native_v1','eligible',true,'winnerSeat',p_winner,'stage',stages,'captures',caps);
 INSERT INTO public.afp_mode_matches(mode_id,server_room_id,status,protocol_version,build_id,verified,result_json,finished_at)
 VALUES(p_mode,p_room::text,'finished',1,'v3.60.26',true,facts,now())
 ON CONFLICT(server_room_id) DO NOTHING RETURNING id INTO mid;
 IF FOUND THEN
   INSERT INTO public.afp_mode_match_players(match_id,user_id,seat)
   SELECT mid,u,i FROM unnest(p_users) WITH ORDINALITY AS p(u,i);
 ELSE
   SELECT id INTO mid FROM public.afp_mode_matches WHERE server_room_id=p_room::text AND verified
     AND status='finished' AND mode_id=p_mode AND result_json=facts FOR UPDATE;
   IF mid IS NULL OR (SELECT array_agg(user_id ORDER BY seat) FROM public.afp_mode_match_players WHERE match_id=mid)
     IS DISTINCT FROM p_users THEN RAISE EXCEPTION 'conflicting_native_result'; END IF;
 END IF;
 RETURN public.afp_settle_mode(p_room::text);
END $$;
REVOKE ALL ON FUNCTION public.afp_native_finish(uuid,text,uuid[],int,int[],int[]) FROM PUBLIC,anon,authenticated;
GRANT EXECUTE ON FUNCTION public.afp_native_finish(uuid,text,uuid[],int,int[],int[]) TO service_role;
COMMIT;
