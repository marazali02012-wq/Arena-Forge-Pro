-- Only an independently reconciled snapshot may be enrolled. Preserve unknown fields.
BEGIN;
CREATE TABLE public.afp_enrollment_backup(
 account uuid PRIMARY KEY, previous_revision bigint NOT NULL, snapshot jsonb NOT NULL,
 recorded_at timestamptz NOT NULL DEFAULT clock_timestamp()
);
ALTER TABLE public.afp_enrollment_backup ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_enrollment_backup FROM PUBLIC,anon,authenticated,service_role;
CREATE FUNCTION public.afp_enroll_verified(p_user uuid,p_revision bigint,p_verified jsonb)
RETURNS bigint LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog AS $$
DECLARE p public.player_profiles%ROWTYPE; r bigint;
BEGIN
 SELECT * INTO STRICT p FROM public.player_profiles WHERE user_id=p_user FOR UPDATE;
 IF p.server_managed THEN
   IF EXISTS(SELECT FROM public.afp_enrollment_backup WHERE account=p_user AND previous_revision=p_revision
      AND snapshot->'save_data'=p_verified) THEN RETURN p_revision+1; END IF;
   RAISE EXCEPTION 'enrollment_conflict';
 END IF;
 IF p.save_revision IS DISTINCT FROM p_revision OR p.save_data IS DISTINCT FROM p_verified
 THEN RAISE EXCEPTION 'snapshot_changed' USING ERRCODE='PT409'; END IF;
 IF jsonb_typeof(p_verified) IS DISTINCT FROM 'object' OR p.coins IS NULL OR p.coins<0 OR p.level IS NULL OR p.level<1
   OR p_verified->'credits' IS DISTINCT FROM to_jsonb(p.coins) OR p_verified->'level' IS DISTINCT FROM to_jsonb(p.level)
   OR jsonb_typeof(coalesce(p_verified->'afpModeRewards','{}'))<>'object'
 THEN RAISE EXCEPTION 'inconsistent_legacy_profile'; END IF;
 INSERT INTO public.afp_enrollment_backup(account,previous_revision,snapshot) VALUES(p_user,p_revision,to_jsonb(p));
 UPDATE public.player_profiles SET server_managed=true WHERE user_id=p_user RETURNING save_revision INTO STRICT r;
 RETURN r;
END $$;
REVOKE ALL ON FUNCTION public.afp_enroll_verified(uuid,bigint,jsonb) FROM PUBLIC,anon,authenticated,service_role;
-- Operator-only escape hatch before any subsequent save or payment.
CREATE FUNCTION public.afp_cancel_enrollment(p_user uuid,p_revision bigint)
RETURNS bigint LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog AS $$
DECLARE r bigint;
BEGIN
 UPDATE public.player_profiles p SET server_managed=false
 WHERE p.user_id=p_user AND p.server_managed AND p.save_revision=p_revision
 AND EXISTS(SELECT FROM public.afp_enrollment_backup b WHERE b.account=p_user
   AND b.previous_revision+1=p_revision AND b.snapshot->'save_data'=p.save_data)
 RETURNING save_revision INTO r;
 IF NOT FOUND THEN RAISE EXCEPTION 'unsafe_enrollment_rollback'; END IF;
 DELETE FROM public.afp_enrollment_backup WHERE account=p_user;
 RETURN r;
END $$;
REVOKE ALL ON FUNCTION public.afp_cancel_enrollment(uuid,bigint) FROM PUBLIC,anon,authenticated,service_role;
COMMIT;
