-- RC1.5 cross-schema profile migration comparison.
-- Run separately before/after migration with writers stopped; keep results private.
-- The seven legacy fields are identical in verified production and QA catalogs.
-- New save_revision/server_managed are deliberately excluded; check them separately.
WITH row_hashes AS (
 SELECT pg_catalog.encode(pg_catalog.sha256(pg_catalog.convert_to(
   jsonb_build_array(id,user_id,extract(epoch FROM created_at),nickname,level,coins,save_data)::text,'UTF8')),'hex') AS h
 FROM public.player_profiles
)
SELECT count(*) AS profile_rows,
 pg_catalog.encode(pg_catalog.sha256(pg_catalog.convert_to(coalesce(string_agg(h,'' ORDER BY h),''),'UTF8')),'hex') AS legacy_profile_sha256
FROM row_hashes;

-- Regression (synthetic only; run separately):
/*
WITH fixture(id,user_id,created_at,nickname,level,coins,save_data,save_revision,server_managed) AS (
 VALUES ('00000000-0000-4000-8000-000000000001'::uuid,'00000000-0000-4000-8000-000000000002'::uuid,'2026-12-13 18:00:00+00'::timestamptz,'QA'::text,2,100,'{"a":1}'::jsonb,1::bigint,false)
), variants AS (
 SELECT 'base' v,* FROM fixture
 UNION ALL SELECT 'new_columns',id,user_id,created_at,nickname,level,coins,save_data,save_revision+1,true FROM fixture
 UNION ALL SELECT 'uid_changed',id,'00000000-0000-4000-8000-000000000003'::uuid,created_at,nickname,level,coins,save_data,save_revision,server_managed FROM fixture
 UNION ALL SELECT 'level_changed',id,user_id,created_at,nickname,level+1,coins,save_data,save_revision,server_managed FROM fixture
 UNION ALL SELECT 'nick_changed',id,user_id,created_at,'QA2',level,coins,save_data,save_revision,server_managed FROM fixture
 UNION ALL SELECT 'time_changed',id,user_id,created_at+interval '1 second',nickname,level,coins,save_data,save_revision,server_managed FROM fixture
 UNION ALL SELECT 'coins_changed',id,user_id,created_at,nickname,level,coins+1,save_data,save_revision,server_managed FROM fixture
 UNION ALL SELECT 'save_changed',id,user_id,created_at,nickname,level,coins,'{"a":2}'::jsonb,save_revision,server_managed FROM fixture
 UNION ALL SELECT 'id_changed','00000000-0000-4000-8000-000000000004'::uuid,user_id,created_at,nickname,level,coins,save_data,save_revision,server_managed FROM fixture
), hashes AS (SELECT v,pg_catalog.encode(pg_catalog.sha256(pg_catalog.convert_to(jsonb_build_array(id,user_id,extract(epoch FROM created_at),nickname,level,coins,save_data)::text,'UTF8')),'hex') h FROM variants)
SELECT v, (h=(SELECT h FROM hashes WHERE v='base'))=(v='new_columns') AS passed FROM hashes WHERE v<>'base' ORDER BY v;
*/
