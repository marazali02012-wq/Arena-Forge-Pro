-- RC1 afpApplyModeSpecificRewardV37858. Only trusted referees submit terminal facts.
BEGIN;
CREATE TABLE public.afp_mode_receipts(
 room text NOT NULL REFERENCES public.afp_mode_matches(server_room_id),
 account uuid NOT NULL REFERENCES public.player_profiles(user_id),
 mode text NOT NULL, entry jsonb NOT NULL, revision bigint NOT NULL,
 PRIMARY KEY(room,account)
);
ALTER TABLE public.afp_mode_receipts ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_mode_receipts FROM PUBLIC,anon,authenticated,service_role;
CREATE FUNCTION public.afp_settle_mode(p_room text) RETURNS int
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog AS $$
DECLARE
 m public.afp_mode_matches%ROWTYPE; p record; facts jsonb; ledger jsonb; rec jsonb; entry jsonb;
 stage int; captures int; winner int; won boolean; outcome text; amount int; bonus int;
 wins int; streak int; rev bigint; n int:=0; seats int; history jsonb;
BEGIN
 SELECT * INTO STRICT m FROM public.afp_mode_matches WHERE server_room_id=p_room FOR UPDATE;
 facts:=m.result_json;
 IF m.verified IS NOT TRUE OR m.status IS DISTINCT FROM 'finished' OR
    facts->>'kind' IS DISTINCT FROM 'native_v1' OR facts->'eligible' IS DISTINCT FROM 'true'::jsonb
    OR m.mode_id IS NULL OR m.mode_id NOT IN ('arena','colossus','boss','tower','campaign','sky','flag','secret','dark')
 THEN RAISE EXCEPTION 'verified_native_result_required'; END IF;
 SELECT count(*) INTO seats FROM public.afp_mode_match_players WHERE match_id=m.id;
 IF jsonb_typeof(facts->'winnerSeat') IS DISTINCT FROM 'number'
 OR (seats=2 AND m.mode_id NOT IN ('arena','secret','dark','flag'))
 THEN RAISE EXCEPTION 'invalid_native_roster'; END IF;
 winner:=(facts->>'winnerSeat')::int;
 IF seats NOT BETWEEN 1 AND 2 OR winner IS NULL OR winner NOT BETWEEN 0 AND 2
 OR EXISTS(SELECT FROM public.afp_mode_match_players WHERE match_id=m.id AND seat NOT BETWEEN 1 AND seats)
 THEN RAISE EXCEPTION 'invalid_native_roster'; END IF;
 FOR p IN SELECT a.user_id,a.save_data,a.server_managed,s.seat FROM public.afp_mode_match_players s
   JOIN public.player_profiles a USING(user_id) WHERE s.match_id=m.id ORDER BY a.user_id FOR UPDATE OF a
 LOOP
   seats:=seats-1;
   IF EXISTS(SELECT FROM public.afp_mode_receipts WHERE room=p_room AND account=p.user_id) THEN CONTINUE; END IF;
   IF NOT p.server_managed THEN RAISE EXCEPTION 'managed_profile_required'; END IF;
   IF jsonb_typeof(facts->'stage') IS DISTINCT FROM 'object'
   OR jsonb_typeof(facts#>ARRAY['stage',p.seat::text]) IS DISTINCT FROM 'number'
   OR (m.mode_id='flag' AND (jsonb_typeof(facts->'captures') IS DISTINCT FROM 'object'
      OR jsonb_typeof(facts#>ARRAY['captures',p.seat::text]) IS DISTINCT FROM 'number'))
   THEN RAISE EXCEPTION 'missing_mode_facts'; END IF;
   stage:=(facts#>>ARRAY['stage',p.seat::text])::int;
   captures:=(facts#>>ARRAY['captures',p.seat::text])::int;
   IF stage IS NULL OR stage<0 OR (m.mode_id='flag' AND (captures IS NULL OR captures<0))
   THEN RAISE EXCEPTION 'missing_mode_facts'; END IF;
   ledger:=coalesce(p.save_data->'afpModeRewards','{}');
   rec:=coalesce(ledger->m.mode_id,'{}');
   IF jsonb_typeof(ledger)<>'object' OR jsonb_typeof(rec)<>'object'
    OR jsonb_typeof(coalesce(rec->'history','[]'))<>'array' THEN RAISE EXCEPTION 'invalid_mode_ledger'; END IF;
   won:=winner=p.seat;
   outcome:=CASE WHEN winner=0 THEN 'draw' WHEN won THEN 'win' ELSE 'loss' END;
   wins:=coalesce((rec->>'wins')::int,0)+won::int;
   streak:=CASE WHEN won THEN coalesce((rec->>'streak')::int,0)+1 ELSE 0 END;
   bonus:=CASE WHEN NOT won THEN 0
    WHEN m.mode_id='arena' AND wins%5=0 THEN 4
    WHEN m.mode_id IN ('colossus','tower') AND stage>0 AND stage%5=0 THEN 3
    WHEN m.mode_id='campaign' AND stage>0 AND stage%10=0 THEN 5
    WHEN m.mode_id='sky' AND stage>0 AND stage%5=0 THEN 4
    WHEN m.mode_id='flag' AND captures>=2 THEN 1
    WHEN m.mode_id='secret' AND stage>=3 THEN 5
    WHEN m.mode_id='dark' AND streak%3=0 THEN 3 ELSE 0 END;
   amount:=CASE WHEN NOT won OR m.mode_id='boss' THEN 0 WHEN m.mode_id IN ('arena','sky','dark') THEN 2 ELSE 1 END+bonus;
   entry:=jsonb_build_object('at',floor(extract(epoch FROM clock_timestamp())*1000),'stage',stage,
     'result',outcome,'tokens',amount,'bonus',bonus);
   SELECT jsonb_agg(value ORDER BY i) INTO history FROM jsonb_array_elements(
     jsonb_build_array(entry)||coalesce(rec->'history','[]')) WITH ORDINALITY h(value,i) WHERE i<=30;
   rec:=rec||jsonb_build_object('wins',wins,'streak',streak,'tokens',least(999999,coalesce((rec->>'tokens')::int,0)+amount),
     'losses',coalesce((rec->>'losses')::int,0)+(outcome='loss')::int,
     'draws',coalesce((rec->>'draws')::int,0)+(winner=0)::int,
     'best',greatest(coalesce((rec->>'best')::int,0),CASE WHEN won THEN coalesce(nullif(stage,0),wins) ELSE 0 END),
     'lastStage',stage,'lastResult',outcome,'lastTokens',amount,'history',history);
   UPDATE public.player_profiles SET save_data=jsonb_set(save_data,'{afpModeRewards}',jsonb_set(ledger,ARRAY[m.mode_id],rec))
     WHERE user_id=p.user_id RETURNING save_revision INTO STRICT rev;
   INSERT INTO public.afp_mode_receipts VALUES(p_room,p.user_id,m.mode_id,entry,rev);
   n:=n+1;
 END LOOP;
 IF seats<>0 THEN RAISE EXCEPTION 'missing_profile'; END IF;
 RETURN n;
END $$;
REVOKE ALL ON FUNCTION public.afp_settle_mode(text) FROM PUBLIC,anon,authenticated;
GRANT EXECUTE ON FUNCTION public.afp_settle_mode(text) TO service_role;
CREATE FUNCTION public.afp_my_mode_receipt(p_room text) RETURNS jsonb
LANGUAGE sql STABLE SECURITY DEFINER SET search_path=pg_catalog AS $$
 SELECT jsonb_build_object('mode',r.mode,'entry',r.entry,'revision',r.revision,'record',a.save_data->'afpModeRewards'->r.mode)
 FROM public.afp_mode_receipts r JOIN public.player_profiles a ON a.user_id=r.account
 WHERE r.account=auth.uid() AND r.room=p_room AND a.save_revision=r.revision
$$;
REVOKE ALL ON FUNCTION public.afp_my_mode_receipt(text) FROM PUBLIC,anon;
GRANT EXECUTE ON FUNCTION public.afp_my_mode_receipt(text) TO authenticated;
COMMIT;
