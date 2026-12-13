-- Claude 13.12.2026 · read-only export of every non-empty public table as exact PostgreSQL JSON text plus a row fingerprint.
-- Run with writers stopped right before migration; store the output only in private storage (it contains player data).
-- Restore check: sunucu/rc1/restore-rehearsal.cjs (the same fingerprint formula must match per table).
SELECT c.relname AS name,
 (xpath('/row/j/text()', query_to_xml(format($q$SELECT coalesce(json_agg(to_jsonb(x) ORDER BY to_jsonb(x)::text),'[]')::text j FROM public.%I x$q$, c.relname), false, true, '')))[1]::text AS rows_json,
 (xpath('/row/f/text()', query_to_xml(format($q$SELECT encode(sha256(convert_to(coalesce(string_agg(encode(sha256(convert_to(to_jsonb(x)::text,'UTF8')),'hex'),'' ORDER BY encode(sha256(convert_to(to_jsonb(x)::text,'UTF8')),'hex')),''),'UTF8')),'hex') f FROM public.%I x$q$, c.relname), false, true, '')))[1]::text AS fp
FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'public' AND c.relkind = 'r'
ORDER BY 1;
