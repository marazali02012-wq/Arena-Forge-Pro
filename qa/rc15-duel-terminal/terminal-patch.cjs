'use strict';
const {createHash}=require('node:crypto');
const fs=require('node:fs');
const PIN='d2d78754023667a6d349498a1d2866830dd18b40';
function patch(src){
 const raw=Buffer.from(src);
 if(createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex')!==PIN)throw Error('upstream host changed; re-audit');
 function edit(a,b){if(src.split(a).length!==2)throw Error('anchor mismatch: '+a);src=src.replace(a,()=>b)}
 edit('async function stop(){','async function stop(keep=false){');
 edit('   if(durable){\n    // Unsettled journal:', '   if(durable&&keep){blocked++;console.error(\'[duel] terminal journal retained for recovery\',id);return}\n   if(durable){\n    // Unsettled journal:');
 const begin='    if(r.verdict){\n     // A peer closing';
 const end='    for(const i of [0,1]){\n     const peer=peers[i];\n     if(!peer)continue;';
 const start=src.indexOf(begin),finish=src.indexOf(end,start);
 if(start<0||finish<0)throw Error('terminal block missing');
 const block=src.slice(start,finish);
 const inner=block.slice(block.indexOf('\n')+1,block.lastIndexOf('     return;\n    }'));
 if(!inner.includes('journal.finish')||!inner.includes('void stop();'))throw Error('unexpected terminal block');
 edit(block,'    if(r.verdict){await settle(r);return}\n');
 edit('  async function tick(){','  async function settle(r){\n'+inner+'  }\n  async function tick(){');
 edit('    if(journal)await journal.step(id,applied.length?applied:null,r.hash);','    if(r.verdict)settling=true;\n    if(journal)await journal.step(id,applied.length?applied:null,r.hash);');
 edit("    console.error('[duel] match stopped',id,e.message);\n    void stop();", "    console.error('[duel] match stopped',id,e.message);\n    void stop(settling);");
 edit("     if(r?.verdict)throw Error('duel_replay_finished');",'     if(r?.verdict){settling=true;await settle(r);return}');
 edit('   }catch(e){void stop();throw e}','   }catch(e){void stop(settling);throw e}');
 return src;
}
module.exports={patch};
if(require.main===module)fs.writeFileSync(process.argv[3],patch(fs.readFileSync(process.argv[2],'utf8')),{flag:'wx'});
