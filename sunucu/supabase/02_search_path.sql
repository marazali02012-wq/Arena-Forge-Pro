-- Supabase advisor 0011 (function_search_path_mutable). NOT APPLIED to production; needs the owner's yes.
-- Both are plain SQL helpers that use only pg_catalog built-ins (checked read-only on 13 Dec 2026),
-- so a fixed search_path changes no result. Rollback: ALTER FUNCTION ... RESET search_path;
BEGIN;
ALTER FUNCTION public.afp__clean(text,integer) SET search_path = pg_catalog;
ALTER FUNCTION public.afp_trophy_pair_ok(integer,integer) SET search_path = pg_catalog;
COMMIT;
