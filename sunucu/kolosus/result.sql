-- Only the trusted server submits the canonical unranked referee outcome.
BEGIN;
CREATE OR REPLACE FUNCTION public.afp_four_result(p_room uuid,p_players uuid[],p_winner text)
RETURNS boolean LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog AS $$
DECLARE mid uuid; result jsonb;
BEGIN
 IF p_room IS NULL OR p_winner IS NULL OR p_winner NOT IN ('A','B','draw')
 OR cardinality(p_players)<>4 OR array_ndims(p_players)<>1
 OR (SELECT count(DISTINCT u) FROM unnest(p_players) u)<>4 THEN
   RAISE EXCEPTION 'invalid_four_result';
 END IF;
 result:=jsonb_build_object('winner',p_winner,'teams',jsonb_build_array('A','A','B','B'),
   'kind','four_seat','ranked',false);
 INSERT INTO public.afp_mode_matches(mode_id,server_room_id,status,protocol_version,build_id,verified,result_json,finished_at)
 VALUES('colossus',p_room::text,'finished',1,'v3.60.26',true,result,now())
 ON CONFLICT(server_room_id) DO NOTHING RETURNING id INTO mid;
 IF NOT FOUND THEN
   SELECT id INTO mid FROM public.afp_mode_matches
   WHERE server_room_id=p_room::text AND mode_id='colossus' AND verified AND status='finished' AND result_json=result;
   IF mid IS NULL OR (SELECT array_agg(user_id ORDER BY seat) FROM public.afp_mode_match_players WHERE match_id=mid)
     IS DISTINCT FROM p_players THEN RAISE EXCEPTION 'conflicting_four_result'; END IF;
   RETURN false;
 END IF;
 INSERT INTO public.afp_mode_match_players(match_id,user_id,seat)
 SELECT mid,uid,seat FROM unnest(p_players) WITH ORDINALITY AS p(uid,seat);
 RETURN true;
END $$;
REVOKE ALL ON FUNCTION public.afp_four_result(uuid,uuid[],text) FROM PUBLIC,anon,authenticated;
GRANT EXECUTE ON FUNCTION public.afp_four_result(uuid,uuid[],text) TO service_role;
COMMIT;
