-- Read-only optional RC327 recovery deployment gate.
-- A missing object is a blocker, not permission to install it.
WITH objects AS (
 SELECT to_regclass('public.afp_running_four') AS tbl,
        to_regprocedure('public.afp_journal_four(text,uuid,integer,text,text)') AS rpc,
        to_regprocedure('public.afp_native_finish(uuid,text,uuid[],integer,integer[],integer[])') AS duel_finish
), checks AS (
 SELECT 'four_journal_table' AS name,tbl IS NOT NULL AS passed FROM objects
 UNION ALL SELECT 'four_journal_rls',coalesce((SELECT relrowsecurity FROM pg_class WHERE oid=tbl),false) FROM objects
 UNION ALL SELECT 'four_journal_no_direct_access',coalesce(NOT EXISTS (
 SELECT 1 FROM unnest(ARRAY['anon','authenticated','service_role']) AS roles(role_name)
 CROSS JOIN unnest(ARRAY['SELECT','INSERT','UPDATE','DELETE','TRUNCATE','REFERENCES','TRIGGER']) AS privileges(priv)
 WHERE has_table_privilege(role_name,tbl,priv)
 OR (priv IN ('SELECT','INSERT','UPDATE','REFERENCES') AND has_any_column_privilege(role_name,tbl,priv))
 ) AND tbl IS NOT NULL,false) FROM objects
 UNION ALL SELECT 'four_journal_rpc',rpc IS NOT NULL FROM objects
 UNION ALL SELECT 'four_journal_rpc_service_only',coalesce(NOT has_function_privilege('anon',rpc,'EXECUTE') AND NOT has_function_privilege('authenticated',rpc,'EXECUTE') AND has_function_privilege('service_role',rpc,'EXECUTE'),false) FROM objects
 UNION ALL SELECT 'four_journal_rpc_pinned_search_path',coalesce((SELECT prosecdef AND proconfig @> ARRAY['search_path=pg_catalog'] FROM pg_proc WHERE oid=rpc),false) FROM objects
 UNION ALL SELECT 'duel_settlement_service_only',coalesce(NOT has_function_privilege('anon',duel_finish,'EXECUTE') AND NOT has_function_privilege('authenticated',duel_finish,'EXECUTE') AND has_function_privilege('service_role',duel_finish,'EXECUTE'),false) FROM objects
)
SELECT count(*) AS total,count(*) FILTER (WHERE passed) AS passed,coalesce(jsonb_agg(name ORDER BY name) FILTER (WHERE NOT passed),'[]'::jsonb) AS failed FROM checks;
