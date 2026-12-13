-- RC1.5 release readiness gate, QA only. Run in the disposable post-migration database.
-- No schema or data changes. Current expected RPC contract is Duet 270dad9e.
-- If multi-room work changes the RPC contract, re-audit rather than bypass this gate.
-- Do not enable new matches until this passes; use the approved deployment procedure.
BEGIN READ ONLY;
SET LOCAL lock_timeout = '3s';
SET LOCAL statement_timeout = '20s';
DO $gate$
DECLARE
 k text;
 rel oid;
 fn oid;
 role_name text;
 running bigint;
 secured boolean;
BEGIN
 FOREACH k IN ARRAY ARRAY['duel','four'] LOOP
  rel := to_regclass(format('public.afp_running_%s',k));
  fn := to_regprocedure(format('public.afp_journal_%s(text,uuid,integer,text,text)',k));
  IF rel IS NULL OR fn IS NULL THEN
   RAISE EXCEPTION 'journal_missing: %',k;
  END IF;
  SELECT relrowsecurity INTO secured FROM pg_class WHERE oid=rel AND relkind IN ('r','p');
  IF secured IS DISTINCT FROM true THEN RAISE EXCEPTION 'journal_rls_missing: %',k; END IF;
  SELECT prosecdef AND coalesce('search_path=pg_catalog'=ANY(proconfig),false)
    INTO secured FROM pg_proc WHERE oid=fn;
  IF secured IS DISTINCT FROM true THEN RAISE EXCEPTION 'journal_rpc_unsafe: %',k; END IF;
  FOREACH role_name IN ARRAY ARRAY['anon','authenticated','service_role'] LOOP
   IF has_function_privilege(role_name,fn,'EXECUTE') IS DISTINCT FROM (role_name='service_role')
      OR has_table_privilege(role_name,rel,'SELECT,INSERT,UPDATE,DELETE,TRUNCATE,REFERENCES,TRIGGER')
      OR has_any_column_privilege(role_name,rel,'SELECT,INSERT,UPDATE,REFERENCES')
   THEN RAISE EXCEPTION 'journal_acl_mismatch: % %',k,role_name; END IF;
  END LOOP;
  EXECUTE format('SELECT count(*) FROM %s',rel::regclass) INTO running;
  IF running<>0 THEN RAISE EXCEPTION 'journal_cutover_refused_active_rooms: % %',k,running; END IF;
  RAISE NOTICE 'journal readiness: % OK (empty, RLS, RPC and ACL)',k;
 END LOOP;
END $gate$;
ROLLBACK;
