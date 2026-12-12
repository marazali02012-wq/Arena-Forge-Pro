-- Co-located trusted DB only. Install after outbox and cloud revision protection.
-- No default payout. Only the backend owner may approve credits per entitlement.
BEGIN;
CREATE TABLE public.afp_champion_credit_approval(
 reward_id text PRIMARY KEY REFERENCES public.afp_kt_candidate_champion_rewards(reward_id),
 credits integer NOT NULL CHECK(credits>0)
);
CREATE TABLE public.afp_champion_credit_receipt(
 reward_id text PRIMARY KEY REFERENCES public.afp_champion_credit_approval(reward_id),
 account_id uuid NOT NULL, amount integer NOT NULL CHECK(amount>0),
 receipt_id uuid NOT NULL UNIQUE DEFAULT gen_random_uuid(),
 paid_at timestamptz NOT NULL DEFAULT clock_timestamp()
);
REVOKE ALL ON public.afp_champion_credit_approval,public.afp_champion_credit_receipt
 FROM PUBLIC,anon,authenticated,service_role,afp_kt_payout_writer,afp_wallet_writer;
ALTER TABLE public.afp_champion_credit_approval ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.afp_champion_credit_receipt ENABLE ROW LEVEL SECURITY;

CREATE FUNCTION public.afp_wallet_deliver_approved_champion_reward(
 rid text, account uuid, tournament uuid, final_id uuid, idem text
) RETURNS jsonb LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE amount_due integer; receipt uuid;
BEGIN
 IF rid IS DISTINCT FROM idem THEN RAISE EXCEPTION 'invalid_reward_key'; END IF;
 SELECT a.credits INTO amount_due FROM public.afp_kt_candidate_champion_rewards r
 JOIN public.afp_champion_credit_approval a USING(reward_id)
 WHERE r.reward_id=rid AND r.account_id=account AND r.tournament_id=tournament
 AND r.final_match_id=final_id FOR UPDATE OF r,a;
 IF NOT FOUND THEN RAISE EXCEPTION 'approved_entitlement_required'; END IF;
 SELECT receipt_id INTO receipt FROM public.afp_champion_credit_receipt
 WHERE reward_id=rid AND account_id=account;
 IF NOT FOUND THEN
   UPDATE public.player_profiles SET coins=coins+amount_due,
     save_data=jsonb_set(save_data,'{credits}',to_jsonb(coins+amount_due),false)
   WHERE user_id=account AND coins>=0 AND save_data->'credits'=to_jsonb(coins);
   IF NOT FOUND THEN RAISE EXCEPTION 'consistent_profile_required'; END IF;
   INSERT INTO public.afp_champion_credit_receipt(reward_id,account_id,amount)
   VALUES(rid,account,amount_due) RETURNING receipt_id INTO receipt;
 END IF;
 RETURN jsonb_build_object('durable',true,'rewardId',rid,'account',account,'receiptId',receipt);
END $$;
REVOKE ALL ON FUNCTION public.afp_wallet_deliver_approved_champion_reward(text,uuid,uuid,uuid,text)
 FROM PUBLIC,anon,authenticated,service_role,afp_kt_payout_writer;
GRANT EXECUTE ON FUNCTION public.afp_wallet_deliver_approved_champion_reward(text,uuid,uuid,uuid,text) TO afp_wallet_writer;
COMMIT;
