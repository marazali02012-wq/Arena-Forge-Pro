'use strict';
const fs=require('node:fs'),{createHash}=require('node:crypto');
const PINS={'host.cjs':'cc80bb00c486b5cc691dfbcb6074dda68606a223','pg327.cjs':'366d1a3b4b66d2b04cd855a8fa167ea0ecfec393','pg327.sql':'c74efe66204753434a9786d7bc4562a0d4dc2a62'};
function patch(kind,src){
 const b=Buffer.from(src);if(!PINS[kind]||createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==PINS[kind])throw Error('upstream changed; re-audit');
 const edit=(a,b)=>{if(src.split(a).length!==2)throw Error('anchor mismatch: '+a);src=src.replace(a,()=>b)};
 if(kind==='host.cjs'){
  // Duet journal already checks its exact engine/RNG identity; do not introduce a second identity format.
  edit('durable=false,ready=false,revision=0','durable=!!saved,ready=false,opening=false,cancelOpening=false,revision=0');
  edit('[duel] terminal journal retained for recovery','[duel] durable journal retained for recovery');
  edit('    if(!ready&&!saved)return void stop();','    if(!ready&&!saved){\n     if(opening){cancelOpening=true;return}\n     return void stop();\n    }');
  edit('   busy=true;\n   try{','   busy=true;\n   let journalWriteUncertain=false;\n   try{');
  edit('    if(journal)await journal.step(id,applied.length?applied:null,r.hash);','    if(journal){\n     journalWriteUncertain=true;\n     await journal.step(id,applied.length?applied:null,r.hash);\n     journalWriteUncertain=false;\n    }');
  edit("    console.error('[duel] match stopped',id,e.message);\n    void stop(settling);","    console.error('[duel] match stopped',id,e.message);\n    void stop(settling||journalWriteUncertain);");
  edit('     await journal.open(id,{mode,seed,users,profiles,stage});\n     durable=true;','     opening=true;durable=true;\n     await journal.open(id,{mode,seed,users,profiles,stage});\n     opening=false;\n     if(cancelOpening){await stop();return}');
  edit('   }catch(e){void stop(settling);throw e}','   }catch(e){void stop(settling||opening||!!saved);throw e}');
 }else if(kind==='pg327.cjs'){
  edit('async function postgresJournal(admin){',"async function postgresJournal(admin,env=process.env){\n const ID=require('../headless/rng-split.cjs').engineId(pin,env,env.AFP_REFEREE_ENGINE==='vm');");
  edit('r.pin!==pin','r.pin!==ID');
  edit("rpc('open',JSON.stringify(setup),pin)","rpc('open',JSON.stringify(setup),ID)");
 }else{
  edit("IF p_hash IS DISTINCT FROM '35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b'","IF p_hash IS NULL OR p_hash !~ '^35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b(:vm-sim)?(:rng2)?$'");
 }
 return src;
}
module.exports={patch};
if(require.main===module)fs.writeFileSync(process.argv[4],patch(process.argv[2],fs.readFileSync(process.argv[3],'utf8')),{flag:'wx'});
