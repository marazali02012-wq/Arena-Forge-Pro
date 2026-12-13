'use strict';
// Exact multi-room journal source from Claude 75541780 / Duet 38041e35.
// QA candidate only. No DB connection; re-audit if the source changes.
const fs=require('node:fs'),{createHash}=require('node:crypto');
const PIN='ffcdfab7103c1dc56148215309a8d48ed693c06a';
function blob(s){const b=Buffer.from(s);return createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')}
function patch(src){
 if(blob(src)!==PIN)throw Error('upstream changed: re-audit');
 function replace(a,b){if(src.split(a).length!==2)throw Error('anchor mismatch');src=src.replace(a,()=>b)}
 replace(' digest text, commands jsonb', ' started_at timestamptz NOT NULL DEFAULT clock_timestamp(),\n digest text, commands jsonb');
 replace('v_users uuid[]; n int;', 'v_users uuid[]; n int; winner int; rank_result jsonb;');
 replace("     ARRAY[(f->'captures'->>0)::int,(f->'captures'->>1)::int]);\n   DELETE",`     ARRAY[(f->'captures'->>0)::int,(f->'captures'->>1)::int]);
   -- The existing trophy authority owns the award and anti-farm rules.
   -- Journal steps and the DB clock jointly bound eligible duration.
   IF s->>'mode'='arena' THEN
     winner:=(f->>'winner')::int;
     rank_result:=public.afp_trophy_settle(p_room::text,
       v_users[CASE WHEN winner=2 THEN 2 ELSE 1 END],
       v_users[CASE WHEN winner=2 THEN 1 ELSE 2 END],winner=0,
       r.started_at,least(clock_timestamp(),r.started_at+r.seq*interval '100 milliseconds'));
     IF rank_result->'ok' IS DISTINCT FROM 'true'::jsonb
       AND coalesce(rank_result->>'reason','') NOT IN ('sure_gecersiz','eslesme_araligi_disi','ayni_rakip_siniri')
     THEN RAISE EXCEPTION 'native_rank_settlement_failed'; END IF;
   END IF;
   DELETE`);
 return src;
}
module.exports={patch,blob};
if(require.main===module){if(process.argv.length!==4)throw Error('usage: rank-multi-patch.cjs exact-journal.sql new-output.sql');fs.writeFileSync(process.argv[3],patch(fs.readFileSync(process.argv[2],'utf8')),{flag:'wx',mode:0o600})}
