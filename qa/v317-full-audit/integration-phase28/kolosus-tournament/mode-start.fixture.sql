-- Disposable compatibility fixture, based on read-only production schema metadata.
-- Auth user FK intentionally omitted; generated test IDs are not real users.
CREATE TABLE public.afp_mode_matches (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
 mode_id text NOT NULL CHECK(mode_id IN ('colossus','boss','tower','campaign','arena','sky','secret','flag','dark')),
 server_room_id text NOT NULL UNIQUE,
 status text NOT NULL DEFAULT 'matched' CHECK(status IN ('matched','started','aborted','finished')),
 protocol_version integer NOT NULL DEFAULT 1,build_id text NOT NULL,verified boolean NOT NULL DEFAULT false,
 result_json jsonb,created_at timestamptz NOT NULL DEFAULT now(),started_at timestamptz,finished_at timestamptz
);
CREATE TABLE public.afp_mode_match_players(
 match_id uuid NOT NULL REFERENCES public.afp_mode_matches(id),
 user_id uuid NOT NULL,seat smallint NOT NULL CHECK(seat>=1 AND seat<=6),
 joined_at timestamptz NOT NULL DEFAULT now(),left_at timestamptz,
 PRIMARY KEY(match_id,user_id)
);
ALTER TABLE public.afp_mode_matches ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.afp_mode_match_players ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_mode_matches,public.afp_mode_match_players FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;
