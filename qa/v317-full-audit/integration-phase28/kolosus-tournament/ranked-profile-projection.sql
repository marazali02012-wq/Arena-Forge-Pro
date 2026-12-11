-- Optional QA migration. Capture only rank owned by the server trophy ledger.
-- Combat levels, deck and items still come from the separate trusted publisher.
BEGIN;
CREATE FUNCTION public.afp_kt_candidate_capture_ranked_progress() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE
 v_players jsonb;
BEGIN
 SELECT jsonb_agg(p.value||jsonb_build_object('rankedProgress',jsonb_build_object(
  'trophies',coalesce(t.trophies,0),'wins',coalesce(t.wins,0),
  'losses',coalesce(t.losses,0),'draws',coalesce(t.draws,0),'legacySeeded',coalesce(t.seeded,false)))
  ORDER BY p.ordinality)
 INTO v_players
 FROM jsonb_array_elements(NEW.body->'players') WITH ORDINALITY p(value,ordinality)
 LEFT JOIN public.afp_player_trophies t ON t.user_id=(p.value->>'userId')::uuid;

 NEW.body=jsonb_set(NEW.body,'{players}',v_players);
 NEW.snapshot_hash=encode(sha256(convert_to(NEW.body::text,'UTF8')),'hex');
 RETURN NEW;
END $$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_capture_ranked_progress()
 FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery,afp_kt_progression_writer;
CREATE TRIGGER afp_kt_candidate_ranked_progress
 BEFORE INSERT ON public.afp_kt_candidate_start_profiles FOR EACH ROW
 EXECUTE FUNCTION public.afp_kt_candidate_capture_ranked_progress();
COMMIT;
