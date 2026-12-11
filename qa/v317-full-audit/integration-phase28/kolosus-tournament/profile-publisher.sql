-- Isolated QA migration. Only a server-owned progression job may execute this RPC.
-- Apply as a database owner after creating afp_kt_progression_writer NOLOGIN.
BEGIN;

REVOKE INSERT, UPDATE, DELETE, TRUNCATE
 ON public.afp_server_combat_profiles
 FROM PUBLIC, anon, authenticated, service_role, afp_kt_verifier, afp_kt_recovery, afp_kt_progression_writer;

CREATE FUNCTION public.afp_kt_publish_combat_profile(
 p_user uuid, p_expected_revision bigint, p_profile text
) RETURNS bigint
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE
 v_profile jsonb;
 v_hash text;
 v_previous public.afp_server_combat_profiles%ROWTYPE;
 v_revision bigint;
BEGIN
 IF p_user IS NULL OR p_expected_revision IS NULL OR p_expected_revision<0
 OR p_profile IS NULL OR octet_length(p_profile) NOT BETWEEN 20 AND 200000
 THEN RAISE EXCEPTION 'invalid_combat_profile'; END IF;

 v_profile=p_profile::jsonb;
 IF jsonb_typeof(v_profile) IS DISTINCT FROM 'object'
 OR jsonb_typeof(v_profile->'preparedDeckTypes') IS DISTINCT FROM 'array'
 OR jsonb_typeof(v_profile->'unlocked') IS DISTINCT FROM 'object'
 OR jsonb_typeof(v_profile->'heroLevels') IS DISTINCT FROM 'object'
 OR jsonb_typeof(v_profile->'af332') IS DISTINCT FROM 'object'
 THEN RAISE EXCEPTION 'invalid_combat_profile'; END IF;
 IF jsonb_array_length(v_profile->'preparedDeckTypes')<>12
 THEN RAISE EXCEPTION 'invalid_combat_profile'; END IF;
 IF EXISTS (
  SELECT 1 FROM jsonb_array_elements(v_profile->'preparedDeckTypes') AS c(card)
  WHERE jsonb_typeof(card)<>'string' OR (card #>> '{}') !~ '^[a-z0-9_-]{1,48}$'
  OR (v_profile->'unlocked'->(card #>> '{}')) IS DISTINCT FROM 'true'::jsonb
 ) THEN RAISE EXCEPTION 'invalid_combat_profile'; END IF;

 v_hash=encode(sha256(convert_to(p_profile,'UTF8')),'hex');
 IF p_expected_revision=0 THEN
  INSERT INTO public.afp_server_combat_profiles(user_id,revision,profile,profile_sha256,source,issued_at)
  VALUES(p_user,1,p_profile,v_hash,'server_progression_v1',clock_timestamp())
  ON CONFLICT (user_id) DO NOTHING RETURNING revision INTO v_revision;
  IF FOUND THEN RETURN v_revision; END IF;
 END IF;

 SELECT * INTO v_previous FROM public.afp_server_combat_profiles WHERE user_id=p_user FOR UPDATE;
 IF NOT FOUND THEN RAISE EXCEPTION 'combat_profile_revision_conflict'; END IF;
 IF v_previous.profile_sha256=v_hash
 AND (v_previous.revision=p_expected_revision OR v_previous.revision-1=p_expected_revision)
 THEN RETURN v_previous.revision; END IF;
 IF v_previous.revision<>p_expected_revision
 THEN RAISE EXCEPTION 'combat_profile_revision_conflict'; END IF;

 UPDATE public.afp_server_combat_profiles
 SET revision=revision+1, profile=p_profile, profile_sha256=v_hash,
     source='server_progression_v1', issued_at=clock_timestamp()
 WHERE user_id=p_user RETURNING revision INTO v_revision;
 RETURN v_revision;
END $$;

REVOKE ALL ON FUNCTION public.afp_kt_publish_combat_profile(uuid,bigint,text)
 FROM PUBLIC, anon, authenticated, service_role, afp_kt_verifier, afp_kt_recovery, afp_kt_progression_writer;
GRANT EXECUTE ON FUNCTION public.afp_kt_publish_combat_profile(uuid,bigint,text) TO afp_kt_progression_writer;
COMMIT;
