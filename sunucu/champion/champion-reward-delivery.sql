-- Install in QA after champion-reward-outbox.sql and wallet.sql. Only a trusted payout worker
-- that has durably delivered an approved reward may acknowledge its receipt.
-- The wallet must use reward_id as its idempotency key before calling this RPC.
BEGIN;

CREATE TABLE public.afp_kt_candidate_champion_deliveries(
 reward_id text PRIMARY KEY REFERENCES public.afp_kt_candidate_champion_rewards(reward_id),
 receipt_id text NOT NULL UNIQUE
);
ALTER TABLE public.afp_kt_candidate_champion_deliveries ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_kt_candidate_champion_deliveries
 FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery,afp_kt_payout_writer;

CREATE FUNCTION public.afp_kt_candidate_confirm_champion_delivery(
 p_reward_id text,p_account uuid,p_receipt_id text
) RETURNS boolean
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE
 v_account uuid; v_existing text;
BEGIN
 IF p_receipt_id IS NULL OR p_receipt_id !~ '^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$' THEN
  RAISE EXCEPTION 'invalid_champion_delivery_receipt';
 END IF;
 SELECT account_id INTO v_account FROM public.afp_kt_candidate_champion_rewards
 WHERE reward_id=p_reward_id FOR UPDATE;
 IF NOT FOUND OR v_account IS DISTINCT FROM p_account THEN
  RAISE EXCEPTION 'champion_entitlement_required';
 END IF;

 IF NOT EXISTS(SELECT FROM public.afp_champion_credit_receipt
   WHERE reward_id=p_reward_id AND account_id=p_account AND receipt_id::text=p_receipt_id)
 THEN RAISE EXCEPTION 'wallet_receipt_required'; END IF;

 INSERT INTO public.afp_kt_candidate_champion_deliveries(reward_id,receipt_id)
 VALUES(p_reward_id,p_receipt_id) ON CONFLICT (reward_id) DO NOTHING;
 IF FOUND THEN RETURN true; END IF;
 SELECT receipt_id INTO STRICT v_existing FROM public.afp_kt_candidate_champion_deliveries
 WHERE reward_id=p_reward_id;
 IF v_existing IS DISTINCT FROM p_receipt_id THEN
  RAISE EXCEPTION 'champion_delivery_conflict';
 END IF;
 RETURN false;
END $$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_confirm_champion_delivery(text,uuid,text)
 FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery,afp_kt_payout_writer;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_confirm_champion_delivery(text,uuid,text) TO afp_kt_payout_writer;

CREATE OR REPLACE FUNCTION public.afp_kt_candidate_champion_reward(p_tournament uuid) RETURNS jsonb
LANGUAGE sql STABLE SECURITY DEFINER SET search_path=pg_catalog,public AS $$
 SELECT jsonb_build_object('tournamentId',r.tournament_id,'finalMatchId',r.final_match_id,
  'account',r.account_id,'rewardId',r.reward_id,'status',CASE
  WHEN d.receipt_id IS NULL THEN 'pending_policy' ELSE 'delivery_confirmed' END)
 FROM public.afp_kt_candidate_champion_rewards r
 LEFT JOIN public.afp_kt_candidate_champion_deliveries d USING(reward_id)
 WHERE r.tournament_id=p_tournament
$$;

-- Only the payout worker can discover undelivered entitlements. This is not
-- a wallet credit or a claim/lease: concurrent delivery must use reward_id
-- as the durable wallet idempotency key.
CREATE FUNCTION public.afp_kt_candidate_pending_champion_deliveries() RETURNS jsonb
LANGUAGE sql STABLE SECURITY DEFINER SET search_path=pg_catalog,public AS $$
 SELECT coalesce(jsonb_agg(jsonb_build_object('rewardId',q.reward_id,
  'account',q.account_id,'tournamentId',q.tournament_id,'finalMatchId',q.final_match_id)
  ORDER BY q.created_at,q.reward_id),'[]'::jsonb)
 FROM (SELECT r.* FROM public.afp_kt_candidate_champion_rewards r
  JOIN public.afp_champion_credit_approval a USING(reward_id)
  WHERE NOT EXISTS(SELECT 1 FROM public.afp_kt_candidate_champion_deliveries d WHERE d.reward_id=r.reward_id)
  ORDER BY r.created_at,r.reward_id LIMIT 32) q
$$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_pending_champion_deliveries()
 FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery,afp_kt_payout_writer;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_pending_champion_deliveries() TO afp_kt_payout_writer;

COMMIT;
