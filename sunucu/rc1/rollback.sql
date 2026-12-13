-- RC1 down-migration (Claude, 13.12.2026). Only BEFORE player writes are opened on the new path.
-- Refuses to run if any profile was enrolled/revised or any new ledger has rows: then reconcile from backup instead.
-- Keeps 01_kupa_otorite's stricter afp_trophy_settle/afp_trophy_seed_me (same signatures, idempotent; v309 leaderboard is re-applied by apply.sql).
BEGIN;
SET LOCAL lock_timeout='3s';
SET LOCAL statement_timeout='60s';
SELECT pg_advisory_xact_lock(28322360);
LOCK TABLE public.player_profiles IN SHARE ROW EXCLUSIVE MODE;
DO $gate$
BEGIN
 IF EXISTS(SELECT FROM public.player_profiles WHERE save_revision<>1 OR server_managed)
 OR EXISTS(SELECT FROM public.afp_reward_grants) OR EXISTS(SELECT FROM public.afp_mode_receipts)
 OR EXISTS(SELECT FROM public.afp_enrollment_backup)
 THEN RAISE EXCEPTION 'rc1_rollback_refused_writes_exist'; END IF;
END $gate$;
DROP FUNCTION public.afp_native_finish(uuid,text,uuid[],int,int[],int[]);
DROP FUNCTION public.afp_cancel_enrollment(uuid,bigint);
DROP FUNCTION public.afp_enroll_verified(uuid,bigint,jsonb);
DROP FUNCTION public.afp_my_mode_receipt(text);
DROP FUNCTION public.afp_settle_mode(text);
DROP FUNCTION public.afp_claim_grant(text,text,bigint);
DROP FUNCTION public.afp_four_result(uuid,uuid[],text);
DROP FUNCTION public.afp_save_profile(jsonb,bigint);
DROP TABLE public.afp_enrollment_backup, public.afp_mode_receipts, public.afp_reward_grants;
DROP TRIGGER afp_save_revision ON public.player_profiles;
DROP FUNCTION public.afp_bump_save_revision();
ALTER TABLE public.player_profiles DROP COLUMN server_managed, DROP COLUMN save_revision;
GRANT SELECT, INSERT, UPDATE, DELETE ON public.player_profiles TO authenticated;
GRANT SELECT, INSERT ON public.player_profiles TO anon;
COMMIT;
