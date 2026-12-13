'use strict';
const fs=require('node:fs'),{createHash}=require('node:crypto');
const PIN='c17ea78b3c0b4e01c9db91e0959eaba77fc87149';
function transform(src){
 const edit=(a,b)=>{if(src.split(a).length!==2)throw Error('anchor mismatch: '+a);src=src.replace(a,()=>b)};
 edit('   busy=true;\n   try{','   busy=true;\n   let journalWriteUncertain=false;\n   try{');
 edit('    if(journal)await journal.step(id,applied.length?applied:null,r.hash);','    if(journal){\n     journalWriteUncertain=true;\n     await journal.step(id,applied.length?applied:null,r.hash);\n     journalWriteUncertain=false;\n    }');
 edit("    console.error('[duel] match stopped',id,e.message);\n    void stop(settling);","    console.error('[duel] match stopped',id,e.message);\n    void stop(settling||journalWriteUncertain);");
 edit('[duel] terminal journal retained for recovery','[duel] durable journal retained for recovery');
 return src;
}
function patch(src){const b=Buffer.from(src);if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==PIN)throw Error('upstream changed; re-audit');return transform(src)}
module.exports={patch};
if(require.main===module)fs.writeFileSync(process.argv[3],patch(fs.readFileSync(process.argv[2],'utf8')),{flag:'wx'});
