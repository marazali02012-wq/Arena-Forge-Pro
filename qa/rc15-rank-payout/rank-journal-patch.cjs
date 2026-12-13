'use strict';
// QA proposal for exact single-room SQL; re-audit against Duet multi-room before integration.
// No database calls. The existing trophy authority controls eligibility and amounts.
const fs=require('node:fs'),{createHash}=require('node:crypto');
const PIN='13707557a040f7ab8eb3f407246d16f044313975';
const blob=s=>{const b=Buffer.from(s);return createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')};
function patch(src){
 if(blob(src)!==PIN)throw Error('upstream changed: re-audit');
 function replace(a,b){if(src.split(a).length!==2)throw Error('anchor mismatch');src=src.replace(a,()=>b)}
 replace(' digest text, commands jsonb', ' started_at timestamptz NOT NULL DEFAULT clock_timestamp(),\n digest text, commands jsonb');
 replace('users uuid[]; n int;', 'users uuid[]; n int; winner int; rank_result jsonb;');
 replace("     ARRAY[(f->'captures'->>0)::int,(f->'captures'->>1)::int]);\n   DELETE", `     ARRAY[(f->'captures'->>0)::int,(f->'captures'->>1)::int]);
   -- Both settlements and the journal deletion share one transaction. The start
   -- is DB-owned and the elapsed bound uses only persisted referee steps.
   -- Do not credit restart downtime or accelerated ticks as match duration.
   IF s->>'mode'='arena' THEN
     winner:=(f->>'winner')::int;
     rank_result:=public.afp_trophy_settle(p_room::text,
       users[CASE WHEN winner=2 THEN 2 ELSE 1 END],
       users[CASE WHEN winner=2 THEN 1 ELSE 2 END],winner=0,
       r.started_at,least(clock_timestamp(),r.started_at+r.seq*interval '100 milliseconds'));
     IF rank_result->'ok' IS DISTINCT FROM 'true'::jsonb
       AND coalesce(rank_result->>'reason','') NOT IN ('sure_gecersiz','eslesme_araligi_disi','ayni_rakip_siniri')
     THEN RAISE EXCEPTION 'native_rank_settlement_failed'; END IF;
   END IF;
   DELETE`);
 return src;
}
module.exports={patch};
if(require.main===module){if(process.argv.length!==4)throw Error('usage: rank-journal-patch.cjs exact-journal.sql new-output.sql');fs.writeFileSync(process.argv[3],patch(fs.readFileSync(process.argv[2],'utf8')),{flag:'wx',mode:0o600})}
