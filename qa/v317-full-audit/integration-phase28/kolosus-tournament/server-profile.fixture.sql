-- Disposable compatibility fixture; no real accounts or progression data.
CREATE TABLE public.afp_server_combat_profiles(
 user_id uuid PRIMARY KEY, revision bigint NOT NULL CHECK(revision>0),
 profile text NOT NULL CHECK(octet_length(profile) BETWEEN 20 AND 200000),
 profile_sha256 text NOT NULL CHECK(profile_sha256=encode(sha256(convert_to(profile,'UTF8')),'hex')),
 source text NOT NULL CHECK(source='server_progression_v1'), issued_at timestamptz NOT NULL
);
ALTER TABLE public.afp_server_combat_profiles ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_server_combat_profiles FROM PUBLIC,anon,authenticated,service_role,afp_kt_verifier,afp_kt_recovery;
