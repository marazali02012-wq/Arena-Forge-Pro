-- QA candidate, installed only after the existing trophy ledger.
-- Read-only recovery of an already committed, exact two-seat receipt.
CREATE FUNCTION public.afp_trophy_candidate_read_receipt(p_match_id text,p_winner uuid,p_loser uuid,p_draw boolean)
RETURNS jsonb LANGUAGE sql STABLE SECURITY DEFINER SET search_path=pg_catalog,public AS $$
 SELECT jsonb_build_object('ok',true,'applied',false,'duplicate',true,
 'winner',jsonb_build_object('user_id',w.user_id,'delta',w.delta,'after',w.trophies_after),
 'loser',jsonb_build_object('user_id',l.user_id,'delta',l.delta,'after',l.trophies_after))
 FROM public.afp_trophy_ledger w JOIN public.afp_trophy_ledger l ON l.match_id=w.match_id
 WHERE w.match_id=p_match_id AND p_winner IS NOT NULL AND p_loser IS NOT NULL AND p_winner<>p_loser
 AND p_draw IS NOT NULL AND w.user_id=p_winner AND l.user_id=p_loser
 AND w.opponent_id=p_loser AND l.opponent_id=p_winner
 AND (SELECT count(*) FROM public.afp_trophy_ledger x WHERE x.match_id=p_match_id)=2
 AND w.outcome=CASE WHEN p_draw THEN 'draw' ELSE 'win' END
 AND l.outcome=CASE WHEN p_draw THEN 'draw' ELSE 'loss' END
 AND w.trophies_before::bigint+w.delta=w.trophies_after AND l.trophies_before::bigint+l.delta=l.trophies_after
 AND w.trophies_after BETWEEN 0 AND 20000 AND l.trophies_after BETWEEN 0 AND 20000
 AND w.trophies_before BETWEEN 0 AND 20000 AND l.trophies_before BETWEEN 0 AND 20000
 AND (CASE WHEN p_draw THEN w.delta=0 AND l.delta=0 ELSE w.delta>=0 AND l.delta<=0 END);
$$;
REVOKE ALL ON FUNCTION public.afp_trophy_candidate_read_receipt(text,uuid,uuid,boolean) FROM PUBLIC,anon,authenticated,service_role;
GRANT EXECUTE ON FUNCTION public.afp_trophy_candidate_read_receipt(text,uuid,uuid,boolean) TO service_role;
