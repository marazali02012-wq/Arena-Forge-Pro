-- RC1.5 backup/restore comparison, same pre-migration schema on both sides.
-- Output is PRIVATE. Do not put results in the public repository.
-- Run in a quiet maintenance window or against an isolated restored copy.
-- This checks player profile rows only; it is not a full database backup.
WITH row_hashes AS (
 SELECT pg_catalog.encode(pg_catalog.sha256(pg_catalog.convert_to(pg_catalog.to_jsonb(p)::text,'UTF8')),'hex') AS h
 FROM public.player_profiles p
)
SELECT count(*) AS profile_rows,
 pg_catalog.encode(pg_catalog.sha256(pg_catalog.convert_to(coalesce(string_agg(h,'' ORDER BY h),''),'UTF8')),'hex') AS profile_sha256
FROM row_hashes;
