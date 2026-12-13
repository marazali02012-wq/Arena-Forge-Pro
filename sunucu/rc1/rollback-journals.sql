-- RC1.5 journal down-migration (Claude, 13.12.2026). Run BEFORE rollback.sql (ChatGPT rc15-rollback-guard pins that file unchanged).
-- Finds the journal objects by name, so it also covers a later journal schema (afp_running_duel*/afp_running_four*,
-- afp_journal_duel*/afp_journal_four*, any signature). Refuses when a journal holds a running match (cancel or settle it first)
-- or when rollback.sql itself would refuse (player writes exist), so either both steps can run or neither starts.
BEGIN;
SET LOCAL lock_timeout='3s';
SET LOCAL statement_timeout='60s';
SELECT pg_advisory_xact_lock(28322360);
LOCK TABLE public.player_profiles IN SHARE ROW EXCLUSIVE MODE;
DO $gate$
DECLARE t regclass; n bigint;
BEGIN
 IF EXISTS(SELECT FROM public.player_profiles WHERE save_revision<>1 OR server_managed)
 OR EXISTS(SELECT FROM public.afp_reward_grants) OR EXISTS(SELECT FROM public.afp_mode_receipts)
 OR EXISTS(SELECT FROM public.afp_enrollment_backup)
 THEN RAISE EXCEPTION 'rc1_rollback_refused_writes_exist'; END IF;
 FOR t IN SELECT c.oid::regclass FROM pg_class c WHERE c.relnamespace='public'::regnamespace AND c.relkind IN ('r','p')
   AND c.relname ~ '^afp_running_(duel|four)' LOOP
  EXECUTE format('LOCK TABLE %s IN ACCESS EXCLUSIVE MODE',t);
  EXECUTE format('SELECT count(*) FROM %s',t) INTO n;
  IF n<>0 THEN RAISE EXCEPTION 'rc1_rollback_refused_running_match: % %',t,n; END IF;
 END LOOP;
END $gate$;
DO $drop$
DECLARE f regprocedure; t regclass;
BEGIN
 FOR f IN SELECT p.oid::regprocedure FROM pg_proc p WHERE p.pronamespace='public'::regnamespace AND p.proname ~ '^afp_journal_(duel|four)' LOOP
  EXECUTE format('DROP FUNCTION %s',f);
 END LOOP;
 FOR t IN SELECT c.oid::regclass FROM pg_class c WHERE c.relnamespace='public'::regnamespace AND c.relkind IN ('r','p')
   AND c.relname ~ '^afp_running_(duel|four)' LOOP
  EXECUTE format('DROP TABLE %s',t);
 END LOOP;
 IF EXISTS(SELECT FROM pg_proc p WHERE p.pronamespace='public'::regnamespace AND p.proname ~ '^afp_journal_(duel|four)')
 OR EXISTS(SELECT FROM pg_class c WHERE c.relnamespace='public'::regnamespace AND c.relname ~ '^afp_running_(duel|four)')
 THEN RAISE EXCEPTION 'rc1_rollback_journal_left'; END IF;
END $drop$;
COMMIT;
