-- Synthetic regression only; no application rows are read or written.
WITH fixture(id,coins,save_data) AS (
 VALUES (1,100,'{"a":1,"b":2}'::jsonb),(2,200,'{"x":3}'::jsonb)
), variants AS (
 SELECT 'base' AS v,id AS ord,id,coins,save_data FROM fixture
 UNION ALL SELECT 'reordered',3-id,id,coins,save_data FROM fixture
 UNION ALL SELECT 'changed',id,id,coins+CASE WHEN id=1 THEN 1 ELSE 0 END,save_data FROM fixture
 UNION ALL SELECT 'missing',id,id,coins,save_data FROM fixture WHERE id=1
 UNION ALL SELECT 'duplicate',id,id,coins,save_data FROM fixture
 UNION ALL SELECT 'duplicate',3,id,coins,save_data FROM fixture WHERE id=1
 UNION ALL SELECT 'save_changed',id,id,coins,CASE WHEN id=1 THEN '{"a":2,"b":2}'::jsonb ELSE save_data END FROM fixture
), hashes AS (
 SELECT v,ord,pg_catalog.encode(pg_catalog.sha256(pg_catalog.convert_to(jsonb_build_object('id',id,'coins',coins,'save_data',save_data)::text,'UTF8')),'hex') h FROM variants
), digests AS (
 SELECT v,count(*) n,pg_catalog.encode(pg_catalog.sha256(pg_catalog.convert_to(coalesce(string_agg(h,'' ORDER BY h),''),'UTF8')),'hex') d,string_agg(h,'' ORDER BY ord) raw_order FROM hashes GROUP BY v
), b AS (SELECT d,n,raw_order FROM digests WHERE v='base')
SELECT v,CASE WHEN v='reordered' THEN digests.d=b.d AND digests.n=b.n AND digests.raw_order<>b.raw_order ELSE digests.d<>b.d END AS passed FROM digests CROSS JOIN b WHERE v<>'base' ORDER BY v;
