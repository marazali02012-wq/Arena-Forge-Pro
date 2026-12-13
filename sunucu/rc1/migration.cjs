'use strict';
const fs=require('node:fs'),path=require('node:path');
function migration(action){
 if(!['check','apply'].includes(action))throw Error('expected check or apply');
 // v309 leaderboard re-applied after 01: production already runs it (excludes banned players); 01 alone would regress it.
 const ordered=['01_kupa_otorite.sql','supabase/v309_trophy_leaderboard.sql','cloud.sql','kolosus/result.sql','rewards.sql','mode-ledger.sql','enroll.sql','duel/finish.sql'];
 const sql=ordered.map(file=>{
   const src=fs.readFileSync(path.join(__dirname,'..',file),'utf8');
   const body=src.replace(/^BEGIN;\s*$/m,'').replace(/^COMMIT;\s*$/m,'');
   if(/^\s*(BEGIN|COMMIT|ROLLBACK);/im.test(body))throw Error('unexpected transaction boundary');
   return '-- '+file+'\n'+body;
 });
 return `BEGIN;
 SET LOCAL lock_timeout='3s';
 SET LOCAL statement_timeout='60s';
 SELECT pg_advisory_xact_lock(28322360);
 LOCK TABLE public.player_profiles IN SHARE ROW EXCLUSIVE MODE;
 CREATE TEMP TABLE rc_before ON COMMIT DROP AS
 SELECT count(*) n FROM public.player_profiles;
 ${sql.join('\n')}
 -- CREATE OR REPLACE resets function settings, so harden after loading SQL.
 ALTER FUNCTION public.afp_trophy_pair_ok(integer,integer) SET search_path = pg_catalog;
 DO $clean$
 BEGIN
   IF to_regprocedure('public.afp__clean(text,integer)') IS NOT NULL THEN
     ALTER FUNCTION public.afp__clean(text,integer) SET search_path = pg_catalog;
   END IF;
 END $clean$;
 DO $gate$
 BEGIN
 IF (SELECT n FROM rc_before)<>(SELECT count(*) FROM public.player_profiles)
 OR EXISTS(SELECT FROM public.player_profiles WHERE save_revision<>1 OR server_managed)
 OR has_function_privilege('authenticated','public.afp_four_result(uuid,uuid[],text)','EXECUTE')
 OR has_function_privilege('anon','public.afp_claim_grant(text,text,bigint)','EXECUTE')
 OR has_any_column_privilege('authenticated','public.player_profiles','UPDATE,INSERT')
 OR has_table_privilege('authenticated','public.afp_reward_grants','INSERT,UPDATE,DELETE')
 OR NOT has_function_privilege('service_role','public.afp_four_result(uuid,uuid[],text)','EXECUTE')
 THEN RAISE EXCEPTION 'rc1_privilege_or_profile_mismatch'; END IF;
 END $gate$;
 ${action==='apply'?'COMMIT':'ROLLBACK'};\n`;
}
module.exports=migration;
if(require.main===module)process.stdout.write(migration(process.argv[2]));
