'use strict';
const fs=require('node:fs'),{createHash}=require('node:crypto');
const PIN='c17ea78b3c0b4e01c9db91e0959eaba77fc87149';
function patch(src){
 const b=Buffer.from(src);if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==PIN)throw Error('upstream changed; re-audit');
 const edit=(a,b)=>{if(src.split(a).length!==2)throw Error('anchor mismatch: '+a);src=src.replace(a,()=>b)};
 // Existing QA guards: engine identity and uncertain step acknowledgment.
 edit('function factory(env,admin){','function factory(env,admin){\n const engineId=env.AFP_REFEREE_ENGINE===\'vm\'?\'vm-sim-v1\':\'chromium-wall-v1\';');
 edit('durable=false,ready=false,revision=0','durable=!!saved,ready=false,opening=false,cancelOpening=false,revision=0');
 edit('[duel] terminal journal retained for recovery','[duel] durable journal retained for recovery');
 edit('    if(!ready&&!saved)return void stop();','    if(!ready&&!saved){\n     if(opening){cancelOpening=true;return}\n     return void stop();\n    }');
 edit('   busy=true;\n   try{','   busy=true;\n   let journalWriteUncertain=false;\n   try{');
 edit('    if(journal)await journal.step(id,applied.length?applied:null,r.hash);','    if(journal){\n     journalWriteUncertain=true;\n     await journal.step(id,applied.length?applied:null,r.hash);\n     journalWriteUncertain=false;\n    }');
 edit("    console.error('[duel] match stopped',id,e.message);\n    void stop(settling);","    console.error('[duel] match stopped',id,e.message);\n    void stop(settling||journalWriteUncertain);");
 // Do not release reservations while the open transaction is in flight.
 edit('     await journal.open(id,{mode,seed,users,profiles,stage});\n     durable=true;', '     opening=true;durable=true;\n     await journal.open(id,{mode,seed,users,profiles,stage,engineId});\n     opening=false;\n     if(cancelOpening){await stop();return}');
 // A failed replay or ambiguous open may represent a paid/unfinished durable match.
 edit('   }catch(e){void stop(settling);throw e}','   }catch(e){void stop(settling||opening||!!saved);throw e}');
 edit('  if(!saved)return null;\n  console.warn','  if(!saved)return null;\n  if(saved.engineId!==engineId)throw Error(\'duel_referee_engine_mismatch\');\n  console.warn');
 return src;
}
module.exports={patch};
if(require.main===module)fs.writeFileSync(process.argv[3],patch(fs.readFileSync(process.argv[2],'utf8')),{flag:'wx'});
