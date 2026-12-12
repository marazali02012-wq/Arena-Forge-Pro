-- Apply together with revision-aware clients. Requires player_profiles.user_id unique.
BEGIN;
ALTER TABLE public.player_profiles ADD COLUMN server_managed boolean NOT NULL DEFAULT false, ADD COLUMN save_revision bigint NOT NULL DEFAULT 1;
CREATE FUNCTION public.afp_bump_save_revision() RETURNS trigger
LANGUAGE plpgsql SET search_path=pg_catalog AS $$
BEGIN
 NEW.save_revision:=OLD.save_revision+1;
 RETURN NEW;
END $$;
CREATE TRIGGER afp_save_revision BEFORE UPDATE ON public.player_profiles
 FOR EACH ROW EXECUTE FUNCTION public.afp_bump_save_revision();
-- Direct upserts bypass compare-and-swap. Keep reads behind existing RLS.
REVOKE INSERT,UPDATE,DELETE ON public.player_profiles FROM PUBLIC,anon,authenticated;
CREATE FUNCTION public.afp_save_profile(p_row jsonb,p_expected bigint)
RETURNS bigint LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog AS $$
DECLARE uid uuid:=auth.uid(); rev bigint;
BEGIN
 IF uid IS NULL OR uid IS DISTINCT FROM (p_row->>'user_id')::uuid
 OR jsonb_typeof(p_row->'save_data') IS DISTINCT FROM 'object'
 OR p_row->'save_data'='{}'::jsonb OR p_expected IS NULL OR p_expected<0
 OR coalesce((p_row->>'level')::int,0)<1 OR coalesce((p_row->>'coins')::int,-1)<0
 OR p_row->'save_data'->'credits' IS DISTINCT FROM p_row->'coins'
 OR p_row->'save_data'->'level' IS DISTINCT FROM p_row->'level'
 THEN RAISE EXCEPTION 'invalid_profile'; END IF;
 IF p_expected=0 THEN
   INSERT INTO public.player_profiles(user_id,nickname,level,coins,save_data,created_at)
   VALUES(uid,left(p_row->>'nickname',40),(p_row->>'level')::int,(p_row->>'coins')::int,p_row->'save_data',now())
   ON CONFLICT(user_id) DO NOTHING RETURNING save_revision INTO rev;
 ELSE
   -- Enrollment requires a trusted import. Never promote a client upload.
   -- Lock before comparing so concurrent payouts cannot be overwritten.
   PERFORM 1 FROM public.player_profiles WHERE user_id=uid AND save_revision=p_expected FOR UPDATE;
   IF FOUND AND EXISTS (
     SELECT FROM public.player_profiles WHERE user_id=uid AND server_managed AND (
       coins IS DISTINCT FROM (p_row->>'coins')::int OR level IS DISTINCT FROM (p_row->>'level')::int OR
       (save_data - ARRAY['preparedDeckTypes','equippedByHero','settings','nickname']) IS DISTINCT FROM
       ((p_row->'save_data') - ARRAY['preparedDeckTypes','equippedByHero','settings','nickname'])
     )
   ) THEN RAISE EXCEPTION 'server_progression_required'; END IF;
   UPDATE public.player_profiles SET nickname=left(p_row->>'nickname',40),
     level=(p_row->>'level')::int,coins=(p_row->>'coins')::int,save_data=p_row->'save_data'
   WHERE user_id=uid AND save_revision=p_expected AND level<=(p_row->>'level')::int
   RETURNING save_revision INTO rev;
 END IF;
 IF rev IS NULL THEN RAISE EXCEPTION 'stale_profile' USING ERRCODE='PT409'; END IF;
 RETURN rev;
END $$;
REVOKE ALL ON FUNCTION public.afp_save_profile(jsonb,bigint) FROM PUBLIC,anon;
GRANT EXECUTE ON FUNCTION public.afp_save_profile(jsonb,bigint) TO authenticated;
COMMIT;
