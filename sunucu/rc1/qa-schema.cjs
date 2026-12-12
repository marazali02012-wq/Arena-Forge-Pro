'use strict';
// Only for a new, isolated Supabase QA project. The caller owns the transaction.
const fs=require('node:fs'),migration=require('./migration.cjs');
const source=__dirname+'/../../qa/v317-full-audit/integration-phase28/kolosus-tournament/';
function schema(){
 const publisher=fs.readFileSync(source+'profile-publisher.sql','utf8')
  .replace(/^BEGIN;|^COMMIT;/gm,'').replaceAll('afp_kt_verifier, afp_kt_recovery, afp_kt_progression_writer','afp_kt_progression_writer');
 const base=`
 CREATE TABLE public.player_profiles(
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(),created_at timestamptz NOT NULL DEFAULT now(),
 user_id uuid NOT NULL UNIQUE REFERENCES auth.users(id) ON DELETE CASCADE,nickname text,
 level integer NOT NULL CHECK(level>0),coins integer NOT NULL CHECK(coins>=0),save_data jsonb NOT NULL);
 CREATE TABLE public.afp_mode_matches(
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(),mode_id text NOT NULL CHECK(mode_id IN ('arena','colossus','boss','tower','campaign','sky','secret','flag','dark')),
 server_room_id text UNIQUE NOT NULL,status text CHECK(status IN ('matched','started','aborted','finished')),
 protocol_version int,build_id text NOT NULL,verified boolean NOT NULL DEFAULT false,result_json jsonb,
 created_at timestamptz DEFAULT now(),started_at timestamptz,finished_at timestamptz);
 CREATE TABLE public.afp_mode_match_players(
 match_id uuid REFERENCES public.afp_mode_matches(id),user_id uuid REFERENCES auth.users(id),
 seat smallint NOT NULL CHECK(seat BETWEEN 1 AND 6),joined_at timestamptz DEFAULT now(),left_at timestamptz,
 UNIQUE(match_id,seat),PRIMARY KEY(match_id,user_id));
 ALTER TABLE public.player_profiles ENABLE ROW LEVEL SECURITY;
 ALTER TABLE public.afp_mode_matches ENABLE ROW LEVEL SECURITY;
 ALTER TABLE public.afp_mode_match_players ENABLE ROW LEVEL SECURITY;
 REVOKE ALL ON public.player_profiles,public.afp_mode_matches,public.afp_mode_match_players FROM PUBLIC,anon,authenticated;
 GRANT SELECT ON public.player_profiles TO authenticated;
 CREATE POLICY profile_owner ON public.player_profiles FOR SELECT TO authenticated USING(user_id=(SELECT auth.uid()));
 CREATE ROLE afp_kt_progression_writer NOLOGIN;
 ${fs.readFileSync(source+'server-profile.fixture.sql','utf8').replace(',afp_kt_verifier,afp_kt_recovery','')}
 ${publisher}
 GRANT SELECT ON public.afp_server_combat_profiles TO service_role;
 GRANT SELECT ON public.player_profiles TO service_role;
 GRANT SELECT, INSERT, UPDATE ON public.afp_mode_matches,public.afp_mode_match_players TO service_role;
 `;
 return base+migration('apply').replace(/^BEGIN;/,'').replace(/COMMIT;\s*$/,'')+`
 REVOKE EXECUTE ON FUNCTION public.afp_bump_save_revision() FROM PUBLIC,anon,authenticated;
 GRANT SELECT ON public.afp_player_trophies TO service_role;
 `;
}
module.exports=schema;
if(require.main===module)process.stdout.write(schema());
