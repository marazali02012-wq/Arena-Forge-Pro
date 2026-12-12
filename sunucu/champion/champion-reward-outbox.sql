-- QA only. A verified final provides one durable entitlement for a future payout policy.
BEGIN;
CREATE TABLE public.afp_kt_candidate_champion_rewards(
 tournament_id uuid PRIMARY KEY REFERENCES public.afp_kt_candidate_state(id),
 final_match_id uuid NOT NULL UNIQUE REFERENCES public.afp_kt_candidate_verified_results(match_id),
 account_id uuid NOT NULL,
 reward_id text NOT NULL UNIQUE,
 created_at timestamptz NOT NULL DEFAULT clock_timestamp()
);
ALTER TABLE public.afp_kt_candidate_champion_rewards ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_kt_candidate_champion_rewards
 FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;

CREATE FUNCTION public.afp_kt_candidate_record_champion_reward() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE
 v_final uuid; v_account uuid; v_reward text:='kolosus:'||NEW.id::text;
BEGIN
 IF OLD.body->>'phase'='complete' OR NEW.body->>'phase' IS DISTINCT FROM 'complete' THEN
  RETURN NEW;
 END IF;
 SELECT r.match_id,(r.body->>'winner')::uuid INTO STRICT v_final,v_account
 FROM jsonb_array_elements(NEW.body->'matches') AS m(body)
 JOIN public.afp_kt_candidate_verified_results r
  ON r.match_id::text=m.body->>'id' AND r.tournament_id=NEW.id
  AND r.result_id=m.body->>'resultId'
 WHERE m.body->>'round'='final' AND m.body->>'status'='done'
 AND r.body->>'outcome'='win' AND r.body->>'winner'=NEW.body->>'champion'
 AND m.body->>'winner'=r.body->>'winner';

 IF NEW.body->'rewardIntent' IS DISTINCT FROM jsonb_build_object(
   'id',v_reward,'account',v_account,'kind','champion','status','pending_policy') THEN
  RAISE EXCEPTION 'invalid_verified_champion_reward';
 END IF;

 INSERT INTO public.afp_kt_candidate_champion_rewards(tournament_id,final_match_id,account_id,reward_id)
 VALUES(NEW.id,v_final,v_account,v_reward);
 RETURN NEW;
END $$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_record_champion_reward()
 FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;

CREATE TRIGGER afp_kt_candidate_champion_reward AFTER UPDATE OF body ON public.afp_kt_candidate_state
FOR EACH ROW EXECUTE FUNCTION public.afp_kt_candidate_record_champion_reward();

CREATE FUNCTION public.afp_kt_candidate_champion_reward(p_tournament uuid) RETURNS jsonb
LANGUAGE sql STABLE SECURITY DEFINER SET search_path=pg_catalog,public AS $$
 SELECT jsonb_build_object('tournamentId',tournament_id,'finalMatchId',final_match_id,
  'account',account_id,'rewardId',reward_id,'status','pending_policy')
 FROM public.afp_kt_candidate_champion_rewards WHERE tournament_id=p_tournament
$$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_champion_reward(uuid)
 FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_champion_reward(uuid) TO service_role;
COMMIT;
