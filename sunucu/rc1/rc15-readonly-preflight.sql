-- RC1.5 (327) catalog-only preflight. No DDL, DML, locks or application RPC calls.
-- Base game commit: fdedc1852e84f3309d9be76a915d9c1a35ca99af
-- QA 17/17 on 2026-12-13; production not migrated (2/17).
-- These are metadata/privilege checks, NOT end-to-end security or migration proof.
-- NULL allow_service means that this role's EXECUTE privilege is not constrained by this check.
-- Run only in the explicitly selected project. Missing objects are reported, not created.
WITH expected(sig,allow_auth,allow_service) AS (VALUES
('public.afp_save_profile(jsonb,bigint)',true,NULL::boolean),
('public.afp_claim_grant(text,text,bigint)',true,NULL::boolean),
('public.afp_my_mode_receipt(text)',true,NULL::boolean),
('public.afp_four_result(uuid,uuid[],text)',false,true),
('public.afp_settle_mode(text)',false,true),
('public.afp_native_finish(uuid,text,uuid[],integer,integer[],integer[])',false,true),
('public.afp_enroll_verified(uuid,bigint,jsonb)',false,false),
('public.afp_cancel_enrollment(uuid,bigint)',false,false)
), f AS (SELECT *,to_regprocedure(sig) oid FROM expected), checks AS (
SELECT sig AS check_name,coalesce(oid IS NOT NULL AND NOT has_function_privilege('anon',oid,'EXECUTE') AND has_function_privilege('authenticated',oid,'EXECUTE')=allow_auth AND (allow_service IS NULL OR has_function_privilege('service_role',oid,'EXECUTE')=allow_service),false) AS passed FROM f
UNION ALL SELECT 'rls:'||t,coalesce((SELECT relrowsecurity FROM pg_class WHERE oid=to_regclass('public.'||t)),false) FROM (VALUES ('afp_reward_grants'),('afp_mode_receipts'),('afp_enrollment_backup'),('player_profiles')) AS e(t)
UNION ALL SELECT 'profile_column:'||c, EXISTS(SELECT 1 FROM information_schema.columns WHERE table_schema='public' AND table_name='player_profiles' AND column_name=c) FROM (VALUES ('save_revision'),('server_managed')) AS e(c)
UNION ALL SELECT 'profile_direct_write_blocked',NOT has_any_column_privilege('authenticated','public.player_profiles','INSERT,UPDATE') AND NOT has_table_privilege('authenticated','public.player_profiles','DELETE')
UNION ALL SELECT 'revision_trigger',EXISTS(SELECT 1 FROM pg_trigger WHERE tgrelid=to_regclass('public.player_profiles') AND tgname='afp_save_revision' AND tgenabled<>'D')
UNION ALL SELECT 'profile_user_unique',EXISTS(SELECT 1 FROM pg_index i JOIN pg_attribute a ON a.attrelid=i.indrelid AND a.attnum=i.indkey[0] WHERE i.indrelid=to_regclass('public.player_profiles') AND i.indisunique AND i.indisvalid AND i.indnkeyatts=1 AND i.indpred IS NULL AND a.attname='user_id')
) SELECT count(*) AS total,count(*) FILTER(WHERE passed) AS passed,coalesce(jsonb_agg(check_name ORDER BY check_name) FILTER(WHERE NOT passed),'[]'::jsonb) AS failed FROM checks;
