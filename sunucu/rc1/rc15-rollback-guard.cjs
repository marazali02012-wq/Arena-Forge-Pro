'use strict';
// Candidate only: never executes SQL. Use an isolated clone first.
// Baseline: node rc15-rollback-guard.cjs fingerprint | psql -XAt -v ON_ERROR_STOP=1
// Capture privately before migration, with all writers stopped.
// Guard: node rc15-rollback-guard.cjs guard <baseline sha256> <exact rollback.sql>
// Review generated SQL privately; no production execution without approval.
// This guards RC1 core tables, not Auth/Storage or later recovery journal migrations.
const fs=require('node:fs'),crypto=require('node:crypto');
const query="WITH rows AS (\n SELECT 'player_profiles' AS kind, jsonb_build_array(id,user_id,extract(epoch FROM created_at),nickname,level,coins,save_data) AS payload FROM public.player_profiles\n UNION ALL SELECT 'afp_mode_matches',to_jsonb(t) FROM public.afp_mode_matches t\n UNION ALL SELECT 'afp_mode_match_players',to_jsonb(t) FROM public.afp_mode_match_players t\n UNION ALL SELECT 'afp_player_trophies',to_jsonb(t) FROM public.afp_player_trophies t\n UNION ALL SELECT 'afp_trophy_ledger',to_jsonb(t) FROM public.afp_trophy_ledger t\n), hashes AS (\n SELECT encode(sha256(convert_to(jsonb_build_array(kind,payload)::text,'UTF8')),'hex') h FROM rows\n)\nSELECT encode(sha256(convert_to(coalesce(string_agg(h,'' ORDER BY h),''),'UTF8')),'hex') AS rollback_fingerprint FROM hashes";
const settings="SET LOCAL TimeZone='UTC';\nSET LOCAL DateStyle='ISO, YMD';\nSET LOCAL IntervalStyle='postgres';\nSET LOCAL search_path=pg_catalog;";
function guarded(src,digest,q,settings){
 if(!/^[a-f0-9]{64}$/.test(digest))throw Error('invalid baseline digest');
 const anchor='LOCK TABLE public.player_profiles IN SHARE ROW EXCLUSIVE MODE;';
 if(src.split(anchor).length!==2)throw Error('rollback anchor mismatch');
 const extra=`\n${settings}\nLOCK TABLE public.afp_mode_matches, public.afp_mode_match_players, public.afp_player_trophies, public.afp_trophy_ledger IN SHARE ROW EXCLUSIVE MODE;\nDO $afp_baseline$\nDECLARE actual text;\nBEGIN\n SELECT rollback_fingerprint INTO actual FROM (${q}) AS fingerprint;\n IF actual IS DISTINCT FROM '${digest}' THEN RAISE EXCEPTION 'rc1_rollback_refused_baseline_changed'; END IF;\nEND $afp_baseline$;\n`;
 return src.replace(anchor,()=>anchor+extra);
}
function main(args){
 if(args[0]==='fingerprint'&&args.length===1)return 'BEGIN ISOLATION LEVEL REPEATABLE READ READ ONLY;\n'+settings+'\n'+query+';\nCOMMIT;\n';
 if(args[0]==='guard'&&args.length===3){
  const raw=fs.readFileSync(args[2]);
  const sha=crypto.createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');
  if(sha!=='0ab69f5250480bf99d71978146d7a78aa1c51d6e')throw Error('upstream rollback blob changed: re-audit');
  return guarded(raw.toString('utf8'),args[1],query,settings);
 }
 throw Error('expected fingerprint or guard <sha256> <rollback.sql>');
}
module.exports={guarded,query,settings,main};
if(require.main===module)process.stdout.write(main(process.argv.slice(2)));
