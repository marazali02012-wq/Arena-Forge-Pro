-- QA candidate: require a persisted start in the existing match tables.
-- A persisted start is necessary but is NOT proof of independently replayed combat.
BEGIN;
CREATE FUNCTION public.afp_kt_candidate_require_started_receipt()
RETURNS trigger LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE mid uuid; started timestamptz; finished timestamptz; st text; roster jsonb; seats integer; total integer;
BEGIN
 SELECT id,started_at,finished_at,status INTO mid,started,finished,st
 FROM public.afp_mode_matches
 WHERE server_room_id=NEW.match_id::text AND mode_id='colossus'
 FOR SHARE;
 IF NOT FOUND OR st NOT IN ('started','finished') OR started IS NULL
 OR NOT isfinite(started) OR started>clock_timestamp()
 OR (st='finished' AND (finished IS NULL OR NOT isfinite(finished) OR finished<started OR finished>clock_timestamp()))
 THEN RAISE EXCEPTION 'verified_match_not_started'; END IF;
 -- The immutable claim and bracket membership are independently checked by
 -- the preceding receipt guard and verified_put. Here bind the stored seats.
 SELECT count(*),count(DISTINCT seat) FILTER(WHERE seat IN(1,2)),
        coalesce(jsonb_agg(user_id::text ORDER BY seat),'[]'::jsonb)
 INTO total,seats,roster FROM public.afp_mode_match_players WHERE match_id=mid;
 IF total<>2 OR seats<>2 OR NOT (roster @> (NEW.body->'players'))
 OR NOT ((NEW.body->'players') @> roster)
 THEN RAISE EXCEPTION 'verified_started_roster_mismatch'; END IF;
 RETURN NEW;
END $$;
REVOKE ALL ON FUNCTION public.afp_kt_candidate_require_started_receipt() FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;
CREATE TRIGGER afp_kt_candidate_verified_start_required
BEFORE INSERT ON public.afp_kt_candidate_verified_results
FOR EACH ROW EXECUTE FUNCTION public.afp_kt_candidate_require_started_receipt();
COMMIT;
