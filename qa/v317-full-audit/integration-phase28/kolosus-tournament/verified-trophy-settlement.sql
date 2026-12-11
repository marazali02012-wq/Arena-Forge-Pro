-- Isolated QA integration. Install after the verifier input guards and 01_kupa_otorite.sql.
-- The existing two-seat trophy policy applies. Bracket champion item rewards stay pending.
BEGIN;
CREATE TABLE public.afp_kt_candidate_trophy_settlements(
 match_id uuid PRIMARY KEY REFERENCES public.afp_kt_candidate_verified_results(match_id),
 receipt jsonb NOT NULL CHECK(jsonb_typeof(receipt)='object')
);
ALTER TABLE public.afp_kt_candidate_trophy_settlements ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_kt_candidate_trophy_settlements
 FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery,afp_kt_progression_writer;

CREATE FUNCTION public.afp_kt_candidate_settle_verified_trophies(p_match uuid) RETURNS jsonb
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
DECLARE
 v_result jsonb; v_journal jsonb; v_started timestamptz; v_finished timestamptz;
 v_record uuid; v_status text; v_players jsonb; v_left uuid; v_right uuid;
 v_winner uuid; v_elapsed bigint; v_draw boolean; v_receipt jsonb;
BEGIN
 SELECT body INTO v_result FROM public.afp_kt_candidate_verified_results WHERE match_id=p_match FOR UPDATE;
 IF NOT FOUND THEN RAISE EXCEPTION 'verified_receipt_required'; END IF;
 SELECT receipt INTO v_receipt FROM public.afp_kt_candidate_trophy_settlements WHERE match_id=p_match;
 IF FOUND THEN RETURN jsonb_build_object('newSettlement',false,'receipt',v_receipt); END IF;

 SELECT body INTO v_journal FROM public.afp_kt_candidate_journals
 WHERE match_id=p_match AND journal_hash=v_result->>'journalHash';
 IF NOT FOUND OR v_result->>'engineBuildSha256' IS DISTINCT FROM '80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d'
 OR coalesce(v_result->>'elapsedMs','') !~ '^[1-9][0-9]{0,5}$'
 THEN RAISE EXCEPTION 'independent_terminal_required'; END IF;
 v_elapsed=(v_result->>'elapsedMs')::bigint;
 IF v_elapsed>185000 OR v_elapsed>(v_journal->'terminal'->>'endedAt')::bigint-(v_journal->'header'->>'startAt')::bigint
 THEN RAISE EXCEPTION 'independent_terminal_time_mismatch'; END IF;

 v_record=(v_journal->'header'->>'recordId')::uuid;
 SELECT status,started_at,finished_at INTO v_status,v_started,v_finished
 FROM public.afp_mode_matches WHERE id=v_record AND mode_id='colossus' AND server_room_id=p_match::text FOR UPDATE;
 IF NOT FOUND OR v_status<>'finished' OR v_started IS NULL OR v_finished IS NULL
 OR NOT isfinite(v_started) OR NOT isfinite(v_finished) OR v_finished<v_started
 THEN RAISE EXCEPTION 'verified_match_not_finished'; END IF;
 v_started=to_timestamp((v_journal->'header'->>'startAt')::bigint/1000.0);
 IF v_started+v_elapsed*interval '1 millisecond'>v_finished+interval '1 second'
 THEN RAISE EXCEPTION 'independent_terminal_time_mismatch'; END IF;
 SELECT jsonb_agg(user_id::text ORDER BY seat) INTO v_players FROM public.afp_mode_match_players WHERE match_id=v_record;
 IF v_players IS DISTINCT FROM v_result->'players' THEN RAISE EXCEPTION 'verified_ordered_roster_mismatch'; END IF;

 v_left=(v_players->>0)::uuid; v_right=(v_players->>1)::uuid;
 v_draw=v_result->>'outcome'='draw';
 v_winner=CASE WHEN v_draw THEN v_left ELSE (v_result->>'winner')::uuid END;
 v_receipt=public.afp_trophy_settle(p_match::text,v_winner,
  CASE WHEN v_winner=v_left THEN v_right ELSE v_left END,v_draw,v_started,v_started+v_elapsed*interval '1 millisecond');
 IF v_receipt->>'reason'='maç_taraflari_uyusmuyor'
 THEN RAISE EXCEPTION 'verified_trophy_ledger_conflict'; END IF;

 INSERT INTO public.afp_kt_candidate_trophy_settlements(match_id,receipt) VALUES(p_match,v_receipt);
 UPDATE public.afp_mode_matches SET verified=true,result_json=v_result||jsonb_build_object('trophySettlement',v_receipt)
 WHERE id=v_record;
 RETURN jsonb_build_object('newSettlement',true,'receipt',v_receipt);
END $$;

-- A delayed relay write can arrive after the independent result is committed.
CREATE FUNCTION public.afp_kt_candidate_preserve_verified_match() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog,public AS $$
BEGIN
 IF OLD.verified AND OLD.mode_id='colossus' THEN
  IF EXISTS(SELECT 1 FROM public.afp_kt_candidate_trophy_settlements
            WHERE match_id::text=OLD.server_room_id) THEN
   NEW.verified=OLD.verified; NEW.result_json=OLD.result_json;
   NEW.status=OLD.status; NEW.finished_at=OLD.finished_at;
  END IF;
 END IF;
 RETURN NEW;
END $$;
CREATE TRIGGER afp_kt_candidate_preserve_verified_match BEFORE UPDATE ON public.afp_mode_matches
FOR EACH ROW EXECUTE FUNCTION public.afp_kt_candidate_preserve_verified_match();

REVOKE ALL ON FUNCTION public.afp_kt_candidate_settle_verified_trophies(uuid),
 public.afp_kt_candidate_preserve_verified_match()
 FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery,afp_kt_progression_writer;
GRANT EXECUTE ON FUNCTION public.afp_kt_candidate_settle_verified_trophies(uuid) TO service_role;
COMMIT;
