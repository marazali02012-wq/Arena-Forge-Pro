-- Optional isolated QA migration after profile-publisher.sql.
-- The backend owner supplies afp_progression_combat_export(user_id uuid,
-- revision bigint, profile text) from server-owned progression and inventory.
-- The export must never project client-writable cloud saves.
BEGIN;

CREATE TABLE public.afp_kt_candidate_progression_sync(
 user_id uuid PRIMARY KEY REFERENCES public.afp_server_combat_profiles(user_id),
 source_revision bigint NOT NULL CHECK(source_revision>0),
 profile_sha256 text NOT NULL
);
ALTER TABLE public.afp_kt_candidate_progression_sync ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_kt_candidate_progression_sync
 FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery,afp_kt_progression_writer;

CREATE FUNCTION public.afp_kt_sync_server_combat_profile(p_user uuid) RETURNS bigint
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE
 v_source_revision bigint; v_profile text; v_source_hash text;
 v_previous public.afp_kt_candidate_progression_sync%ROWTYPE;
 v_published_revision bigint; v_published_hash text;
BEGIN
 IF p_user IS NULL THEN RAISE EXCEPTION 'progression_account_required'; END IF;
 IF to_regclass('public.afp_progression_combat_export') IS NULL THEN
  RAISE EXCEPTION 'progression_source_unavailable';
 END IF;

 -- Serialize reads and publications for the same account, including its first publication.
 PERFORM pg_advisory_xact_lock(hashtextextended('afp:kt:progression:'||p_user::text,0));
 SELECT revision,profile INTO STRICT v_source_revision,v_profile
 FROM public.afp_progression_combat_export WHERE user_id=p_user;
 IF v_source_revision IS NULL OR v_source_revision<1
 OR v_profile IS NULL OR octet_length(v_profile) NOT BETWEEN 20 AND 200000
 THEN RAISE EXCEPTION 'invalid_progression_source'; END IF;
 v_source_hash=encode(sha256(convert_to(v_profile,'UTF8')),'hex');

 SELECT revision,profile_sha256 INTO v_published_revision,v_published_hash
 FROM public.afp_server_combat_profiles WHERE user_id=p_user FOR UPDATE;
 SELECT * INTO v_previous FROM public.afp_kt_candidate_progression_sync WHERE user_id=p_user;
 IF FOUND THEN
  IF v_source_revision<v_previous.source_revision
    OR (v_source_revision=v_previous.source_revision AND v_source_hash<>v_previous.profile_sha256)
  THEN RAISE EXCEPTION 'progression_source_revision_conflict'; END IF;
  IF v_published_hash IS DISTINCT FROM v_previous.profile_sha256
  THEN RAISE EXCEPTION 'progression_publication_conflict'; END IF;
  IF v_source_revision=v_previous.source_revision THEN RETURN v_published_revision; END IF;
 END IF;

 v_published_revision=public.afp_kt_publish_combat_profile(p_user,coalesce(v_published_revision,0),v_profile);
 INSERT INTO public.afp_kt_candidate_progression_sync(user_id,source_revision,profile_sha256)
 VALUES(p_user,v_source_revision,v_source_hash)
 ON CONFLICT (user_id) DO UPDATE SET source_revision=EXCLUDED.source_revision,profile_sha256=EXCLUDED.profile_sha256;
 RETURN v_published_revision;
END $$;
REVOKE ALL ON FUNCTION public.afp_kt_sync_server_combat_profile(uuid)
 FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery,afp_kt_progression_writer;
GRANT EXECUTE ON FUNCTION public.afp_kt_sync_server_combat_profile(uuid) TO afp_kt_progression_writer;
COMMIT;
