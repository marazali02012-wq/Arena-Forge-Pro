-- Isolated tournament persistence candidate. Service role only; no live migration.
-- The game server must authenticate callers and validate the bracket transition.
CREATE TABLE public.afp_kt_candidate_state (
 id uuid PRIMARY KEY,
 revision bigint NOT NULL DEFAULT 0 CHECK (revision >= 0),
 body jsonb NOT NULL CHECK (jsonb_typeof(body)='object'),
 updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE public.afp_kt_candidate_members (
 account_id uuid PRIMARY KEY,
 tournament_id uuid NOT NULL REFERENCES public.afp_kt_candidate_state(id) ON DELETE CASCADE
);
ALTER TABLE public.afp_kt_candidate_state ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.afp_kt_candidate_members ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_kt_candidate_state, public.afp_kt_candidate_members FROM PUBLIC, anon, authenticated, service_role;

CREATE FUNCTION public.afp_kt_candidate_create(p_body jsonb) RETURNS boolean
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog,public AS $$
BEGIN
 IF p_body IS NULL OR p_body->>'phase' IS DISTINCT FROM 'queue'
 OR p_body->'players' IS DISTINCT FROM '[]'::jsonb
 OR p_body->'matches' IS DISTINCT FROM '[]'::jsonb
 OR p_body->'revision' IS DISTINCT FROM '0'::jsonb
 OR p_body->'champion' IS DISTINCT FROM 'null'::jsonb
 OR p_body->'rewardIntent' IS DISTINCT FROM 'null'::jsonb
 THEN RAISE EXCEPTION 'invalid_initial_state'; END IF;
 INSERT INTO public.afp_kt_candidate_state(id,body) VALUES ((p_body->>'id')::uuid,p_body)
 ON CONFLICT (id) DO NOTHING;
 RETURN FOUND;
END $$;

CREATE FUNCTION public.afp_kt_candidate_load(p_id uuid) RETURNS jsonb
LANGUAGE sql SECURITY DEFINER SET search_path = pg_catalog,public AS $$
 SELECT body FROM public.afp_kt_candidate_state WHERE id=p_id
$$;

CREATE FUNCTION public.afp_kt_candidate_cas(p_id uuid,p_revision bigint,p_next jsonb) RETURNS boolean
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog,public AS $$
DECLARE oldbody jsonb; oldrev bigint; member uuid;
BEGIN
 SELECT body,revision INTO oldbody,oldrev FROM public.afp_kt_candidate_state WHERE id=p_id FOR UPDATE;
 IF NOT FOUND OR oldrev IS DISTINCT FROM p_revision THEN RETURN false; END IF;
 IF p_next IS NULL OR p_next->>'id' IS DISTINCT FROM p_id::text
 OR p_next->'revision' IS DISTINCT FROM to_jsonb(p_revision+1)
 OR coalesce(p_next->>'phase','') NOT IN ('queue','semifinal','final','complete')
 OR jsonb_typeof(p_next->'players') IS DISTINCT FROM 'array'
 THEN RAISE EXCEPTION 'invalid_transition'; END IF;
 IF jsonb_array_length(p_next->'players')>4
 OR (SELECT count(DISTINCT x::uuid) FROM jsonb_array_elements_text(p_next->'players') a(x))<>jsonb_array_length(p_next->'players')
 OR (p_next->>'phase'<>'queue' AND jsonb_array_length(p_next->'players')<>4)
 OR (oldbody->>'phase'<>'queue' AND oldbody->'players' IS DISTINCT FROM p_next->'players')
 OR oldbody->>'phase'='complete'
 THEN RAISE EXCEPTION 'invalid_roster'; END IF;
 -- Only trusted bracket code may call this CAS. It is not a result verifier.
 -- Lock existing memberships, and insert new memberships in canonical order.
 BEGIN
  IF p_next->>'phase'<>'complete' THEN
   FOR member IN SELECT x::uuid FROM jsonb_array_elements_text(p_next->'players') a(x) ORDER BY x::uuid LOOP
    INSERT INTO public.afp_kt_candidate_members(account_id,tournament_id) VALUES(member,p_id)
    ON CONFLICT(account_id) DO NOTHING;
    IF NOT EXISTS(SELECT 1 FROM public.afp_kt_candidate_members WHERE account_id=member AND tournament_id=p_id)
    THEN RAISE EXCEPTION 'account_in_other_tournament'; END IF;
   END LOOP;
  END IF;
  DELETE FROM public.afp_kt_candidate_members m WHERE m.tournament_id=p_id
    AND (p_next->>'phase'='complete' OR NOT EXISTS(SELECT 1 FROM jsonb_array_elements_text(p_next->'players') a(x) WHERE x::uuid=m.account_id));
  UPDATE public.afp_kt_candidate_state SET revision=p_revision+1,body=p_next,updated_at=now() WHERE id=p_id;
 EXCEPTION WHEN unique_violation THEN
  RAISE EXCEPTION 'account_in_other_tournament';
 END;
 RETURN true;
END $$;

REVOKE ALL ON FUNCTION public.afp_kt_candidate_create(jsonb),public.afp_kt_candidate_load(uuid),public.afp_kt_candidate_cas(uuid,bigint,jsonb) FROM PUBLIC,anon,authenticated;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_create(jsonb),public.afp_kt_candidate_load(uuid),public.afp_kt_candidate_cas(uuid,bigint,jsonb) TO service_role;

-- Recover active assignment by server-authenticated account after process restart.
CREATE FUNCTION public.afp_kt_candidate_find(p_account uuid) RETURNS jsonb
LANGUAGE sql SECURITY DEFINER SET search_path = pg_catalog,public AS $$
 SELECT s.body FROM public.afp_kt_candidate_members m
 JOIN public.afp_kt_candidate_state s ON s.id=m.tournament_id
 WHERE m.account_id=p_account
$$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_find(uuid) FROM PUBLIC,anon,authenticated;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_find(uuid) TO service_role;
