-- Isolated QA migration: a trusted verifier cannot settle an unopened match.
-- Install after room-claim.sql and verified-results.sql, before accepting receipts.
BEGIN;
CREATE FUNCTION public.afp_kt_candidate_require_claimed_receipt()
RETURNS trigger LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
BEGIN
 IF NOT EXISTS (
  SELECT 1 FROM public.afp_kt_candidate_room_claims c
  WHERE c.match_id=NEW.match_id AND c.tournament_id=NEW.tournament_id
 ) THEN RAISE EXCEPTION 'verified_room_not_claimed'; END IF;
 RETURN NEW;
END $$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_require_claimed_receipt() FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;
CREATE TRIGGER afp_kt_candidate_verified_room_claim_required
BEFORE INSERT ON public.afp_kt_candidate_verified_results
FOR EACH ROW EXECUTE FUNCTION public.afp_kt_candidate_require_claimed_receipt();
COMMIT;
