-- Claude 13.12.2026 · read-only export of the durable Supabase Auth tables (accounts, login identities, auth schema version)
-- with exact column types and the same row fingerprint as rc15-public-export.sql. Run with writers stopped, right before migration.
-- Store the output only in private storage: it holds e-mail addresses, provider ids and password hashes.
-- Not exported on purpose: sessions, refresh_tokens, one_time_tokens, flow_state, mfa_amr_claims (live short-lived credentials;
-- restoring them is not needed, a player signs in again, and copying them would hand out working tokens).
-- Restore check: sunucu/rc1/restore-rehearsal.cjs (auth tables are restored first, then public tables, then foreign keys are verified).
SELECT c.relname AS name,
 (SELECT json_agg(json_build_object('name',a.attname,'type',format_type(a.atttypid,a.atttypmod),'notnull',a.attnotnull,'generated',a.attgenerated<>'') ORDER BY a.attnum)::text
    FROM pg_attribute a WHERE a.attrelid=c.oid AND a.attnum>0 AND NOT a.attisdropped) AS columns_json,
 (SELECT string_agg(a.attname,',' ORDER BY array_position(i.indkey::int2[],a.attnum)) FROM pg_index i JOIN pg_attribute a ON a.attrelid=i.indrelid AND a.attnum=ANY(i.indkey)
    WHERE i.indrelid=c.oid AND i.indisprimary) AS primary_key,
 (xpath('/row/j/text()', query_to_xml(format($q$SELECT coalesce(json_agg(to_jsonb(x) ORDER BY to_jsonb(x)::text),'[]')::text j FROM auth.%I x$q$, c.relname), false, true, '')))[1]::text AS rows_json,
 (xpath('/row/f/text()', query_to_xml(format($q$SELECT encode(sha256(convert_to(coalesce(string_agg(encode(sha256(convert_to(to_jsonb(x)::text,'UTF8')),'hex'),'' ORDER BY encode(sha256(convert_to(to_jsonb(x)::text,'UTF8')),'hex')),''),'UTF8')),'hex') f FROM auth.%I x$q$, c.relname), false, true, '')))[1]::text AS fp
FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'auth' AND c.relkind = 'r' AND c.relname IN ('users','identities','schema_migrations')
ORDER BY 1;
