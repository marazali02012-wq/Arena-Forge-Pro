-- QA candidate, NOT applied. Include this body in the final atomic RC1 migration,
-- after 01_kupa_otorite.sql and before COMMIT. No player rows are read or changed.
-- Read-only catalog audit: production lacked all four SELECT permissions;
-- QA has table SELECT. Preserve existing permissions; do not blanket-revoke.
DO $pre$
BEGIN
 IF NOT (SELECT relrowsecurity FROM pg_class WHERE oid='public.afp_trophy_ledger'::regclass)
 OR NOT (SELECT rolbypassrls FROM pg_roles WHERE rolname='service_role')
 THEN RAISE EXCEPTION 'rank_ledger_rls_contract_mismatch'; END IF;
 IF EXISTS (
   SELECT FROM unnest(ARRAY['anon','authenticated']) AS r(role_name)
   WHERE has_any_column_privilege(r.role_name,'public.afp_trophy_ledger','SELECT,INSERT,UPDATE,REFERENCES')
      OR has_table_privilege(r.role_name,'public.afp_trophy_ledger','DELETE,TRUNCATE,TRIGGER')
 ) THEN RAISE EXCEPTION 'rank_ledger_application_acl_mismatch'; END IF;
END $pre$;

-- Exactly the columns queried by Duet 971f3699; no write grant.
GRANT SELECT (match_id, user_id, delta, trophies_after)
 ON TABLE public.afp_trophy_ledger TO service_role;

DO $post$
BEGIN
 IF EXISTS (
   SELECT FROM unnest(ARRAY['match_id','user_id','delta','trophies_after']) AS c(col)
   WHERE NOT has_column_privilege('service_role','public.afp_trophy_ledger',c.col,'SELECT')
 ) THEN RAISE EXCEPTION 'rank_ledger_service_read_missing'; END IF;
 IF EXISTS (
   SELECT FROM unnest(ARRAY['anon','authenticated']) AS r(role_name)
   WHERE has_any_column_privilege(r.role_name,'public.afp_trophy_ledger','SELECT,INSERT,UPDATE,REFERENCES')
      OR has_table_privilege(r.role_name,'public.afp_trophy_ledger','DELETE,TRUNCATE,TRIGGER')
 ) THEN RAISE EXCEPTION 'rank_ledger_application_acl_mismatch'; END IF;
END $post$;

-- Run with a migration administrator allowed to SET ROLE. No player data returned.
SET LOCAL ROLE service_role;
SELECT user_id, delta, trophies_after
 FROM public.afp_trophy_ledger
 WHERE match_id = '__rc15_acl_probe__' LIMIT 0;
RESET ROLE;

-- Rollback: only if the pre-migration ACL snapshot confirms these specific
-- column grants were absent, revoke those grants from service_role in the
-- guarded atomic down-migration. Do NOT remove preexisting table SELECT.
-- REVOKE SELECT (match_id, user_id, delta, trophies_after)
--  ON TABLE public.afp_trophy_ledger FROM service_role;
-- Acceptance: disposable PG + real service-role REST read with a synthetic
-- match, authenticated and anon direct reads refused, atomic rollback restores ACL.
