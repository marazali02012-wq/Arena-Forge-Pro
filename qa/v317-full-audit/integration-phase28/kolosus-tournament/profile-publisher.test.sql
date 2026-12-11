\set ON_ERROR_STOP on
BEGIN;
DO $$
DECLARE
 uid uuid='00000000-0000-0000-0000-000000000701';
 first text;
 next text;
 actor text;
 got bigint;
BEGIN
 SELECT jsonb_build_object('preparedDeckTypes',jsonb_agg('card_'||n ORDER BY n),
 'unlocked',jsonb_object_agg('card_'||n,true),'heroLevels','{}'::jsonb,'af332','{}'::jsonb)::text
 INTO first FROM generate_series(1,12) n;
 next=jsonb_set(first::jsonb,'{heroLevels,card_1}','2'::jsonb)::text;
 FOREACH actor IN ARRAY ARRAY['anon','authenticated','service_role','afp_kt_verifier','afp_kt_recovery'] LOOP
  EXECUTE format('SET LOCAL ROLE %I',actor);
  BEGIN
   PERFORM public.afp_kt_publish_combat_profile(uid,0,first);
   RAISE EXCEPTION 'unexpected publisher access for %',actor;
  EXCEPTION WHEN insufficient_privilege THEN NULL;
  END;
  RESET ROLE;
 END LOOP;

 SET LOCAL ROLE afp_kt_progression_writer;
 IF public.afp_kt_publish_combat_profile(uid,0,first)<>1 THEN RAISE EXCEPTION 'initial version failed'; END IF;
 IF public.afp_kt_publish_combat_profile(uid,0,first)<>1 THEN RAISE EXCEPTION 'initial retry failed'; END IF;
 IF public.afp_kt_publish_combat_profile(uid,1,next)<>2 THEN RAISE EXCEPTION 'update failed'; END IF;
 IF public.afp_kt_publish_combat_profile(uid,1,next)<>2 THEN RAISE EXCEPTION 'update retry failed'; END IF;
 BEGIN
  PERFORM public.afp_kt_publish_combat_profile(uid,1,first);
  RAISE EXCEPTION 'unexpected stale write';
 EXCEPTION WHEN raise_exception THEN
  IF SQLERRM<>'combat_profile_revision_conflict' THEN RAISE; END IF;
 END;
 BEGIN
  PERFORM public.afp_kt_publish_combat_profile(uid,2,'{"preparedDeckTypes":[]}');
  RAISE EXCEPTION 'unexpected malformed profile';
 EXCEPTION WHEN raise_exception THEN
  IF SQLERRM<>'invalid_combat_profile' THEN RAISE; END IF;
 END;
 BEGIN
  UPDATE public.afp_server_combat_profiles SET revision=99 WHERE user_id=uid;
  RAISE EXCEPTION 'unexpected direct profile write';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 RESET ROLE;

 SELECT revision INTO STRICT got FROM public.afp_server_combat_profiles
 WHERE user_id=uid AND profile=next AND profile_sha256=encode(sha256(convert_to(next,'UTF8')),'hex');
 IF got<>2 THEN RAISE EXCEPTION 'persisted profile mismatch'; END IF;
END $$;
ROLLBACK;
