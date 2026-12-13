'use strict';
const fs=require('node:fs'),{createHash}=require('node:crypto');
const PIN='c17ea78b3c0b4e01c9db91e0959eaba77fc87149';
function transform(src){
 const edit=(a,b)=>{if(src.split(a).length!==2)throw Error('anchor mismatch: '+a);src=src.replace(a,()=>b)};
 edit('function factory(env,admin){','function factory(env,admin){\n const engineId=env.AFP_REFEREE_ENGINE===\'vm\'?\'vm-sim-v1\':\'chromium-wall-v1\';');
 edit('await journal.open(id,{mode,seed,users,profiles,stage});','await journal.open(id,{mode,seed,users,profiles,stage,engineId});');
 edit('  if(!saved)return null;\n  console.warn','  if(!saved)return null;\n  if(saved.engineId!==engineId)throw Error(\'duel_referee_engine_mismatch\');\n  console.warn');
 return src;
}
function patch(src){const b=Buffer.from(src);if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==PIN)throw Error('upstream changed; re-audit');return transform(src)}
module.exports={patch};
if(require.main===module)fs.writeFileSync(process.argv[3],patch(fs.readFileSync(process.argv[2],'utf8')),{flag:'wx'});
