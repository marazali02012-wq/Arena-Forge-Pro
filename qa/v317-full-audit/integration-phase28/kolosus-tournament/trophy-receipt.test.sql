-- Test against the actual isolated trophy schema, not a replacement table.
BEGIN;
INSERT INTO public.afp_trophy_ledger(match_id,user_id,opponent_id,outcome,delta,trophies_before,trophies_after) VALUES
('qa-receipt-win','60000000-0000-0000-0000-000000000001','60000000-0000-0000-0000-000000000002','win',20,100,120),
('qa-receipt-win','60000000-0000-0000-0000-000000000002','60000000-0000-0000-0000-000000000001','loss',-10,100,90),
('qa-receipt-draw','60000000-0000-0000-0000-000000000001','60000000-0000-0000-0000-000000000002','draw',0,120,120),
('qa-receipt-draw','60000000-0000-0000-0000-000000000002','60000000-0000-0000-0000-000000000001','draw',0,90,90),
('qa-receipt-half','60000000-0000-0000-0000-000000000001','60000000-0000-0000-0000-000000000002','win',20,100,120),
('qa-receipt-bad','60000000-0000-0000-0000-000000000001','60000000-0000-0000-0000-000000000002','win',20,100,130),
('qa-receipt-bad','60000000-0000-0000-0000-000000000002','60000000-0000-0000-0000-000000000001','loss',-10,100,90);
SET LOCAL ROLE service_role;
DO $$ DECLARE a uuid:='60000000-0000-0000-0000-000000000001'; b uuid:='60000000-0000-0000-0000-000000000002'; r jsonb;
BEGIN
 r:=public.afp_trophy_candidate_read_receipt('qa-receipt-win',a,b,false);
 IF r IS NULL OR r->>'ok'<>'true' OR r->>'duplicate'<>'true' OR r->>'applied'<>'false' OR (r#>>'{winner,after}')::int<>120 OR (r#>>'{loser,delta}')::int<>-10 THEN RAISE EXCEPTION 'win receipt'; END IF;
 IF public.afp_trophy_candidate_read_receipt('qa-receipt-draw',a,b,true) IS NULL THEN RAISE EXCEPTION 'draw receipt'; END IF;
 IF public.afp_trophy_candidate_read_receipt('qa-receipt-win',a,b,true) IS NOT NULL OR public.afp_trophy_candidate_read_receipt('qa-receipt-draw',a,b,false) IS NOT NULL THEN RAISE EXCEPTION 'outcome mismatch'; END IF;
 IF public.afp_trophy_candidate_read_receipt('qa-receipt-win',b,a,false) IS NOT NULL THEN RAISE EXCEPTION 'wrong seats'; END IF;
 IF public.afp_trophy_candidate_read_receipt('qa-receipt-half',a,b,false) IS NOT NULL THEN RAISE EXCEPTION 'partial record'; END IF;
 IF public.afp_trophy_candidate_read_receipt('qa-receipt-bad',a,b,false) IS NOT NULL THEN RAISE EXCEPTION 'bad arithmetic'; END IF;
 IF public.afp_trophy_candidate_read_receipt('qa-receipt-missing',a,b,false) IS NOT NULL THEN RAISE EXCEPTION 'missing record'; END IF;
 RAISE NOTICE 'receipt seven functional groups PASS';
END $$;
RESET ROLE;
DO $$ BEGIN
 IF has_function_privilege('anon','public.afp_trophy_candidate_read_receipt(text,uuid,uuid,boolean)','EXECUTE') OR has_function_privilege('authenticated','public.afp_trophy_candidate_read_receipt(text,uuid,uuid,boolean)','EXECUTE') THEN RAISE EXCEPTION 'unauthorized reader'; END IF;
 IF (SELECT count(*) FROM public.afp_trophy_ledger WHERE match_id LIKE 'qa-receipt-%')<>7 THEN RAISE EXCEPTION 'ledger mutated'; END IF;
 RAISE NOTICE 'receipt role and immutable ledger groups PASS';
END $$;
ROLLBACK;
