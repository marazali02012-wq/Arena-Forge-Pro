'use strict';
const {patch}=require('./patch.cjs');
function transportPatch(raw){
 let src=patch('host.cjs',raw);
 const edit=(a,b)=>{if(src.split(a).length!==2)throw Error('anchor mismatch: '+a);src=src.replace(a,()=>b)};
 edit('  const send=(i,msg)=>{const ws=peers[i];if(ws?.readyState===1)ws.send(JSON.stringify({...msg,matchId:id,seat:i+1}))};',`  function disconnect(i,ws){
   if(peers[i]!==ws)return;
   peers[i]=null;away[i]=Date.now();
   try{if(ws.readyState===1)ws.close()}catch{}
  }
  const send=(i,msg)=>{const ws=peers[i];if(!ws)return;
   if(ws.readyState!==1){disconnect(i,ws);return}
   try{ws.send(JSON.stringify({...msg,matchId:id,seat:i+1}))}catch{disconnect(i,ws)}
  };`);
 edit('   for(const ws of peers)if(ws?.readyState===1)ws.close();','   for(const ws of peers)try{if(ws?.readyState===1)ws.close()}catch{}');
 edit('   if(old&&old!==ws&&old.readyState===1)old.close();','   if(old&&old!==ws&&old.readyState===1)try{old.close()}catch{}');
 edit('     if(peer.bufferedAmount>1024*1024){peer.close();continue}','     if(peer.bufferedAmount>1024*1024){disconnect(i,peer);continue}');
 edit('    void stop(settling||journalWriteUncertain);','    // An unexpected game/transport failure must not delete the last durable checkpoint.\n    void stop(durable||settling||journalWriteUncertain);');
 return src;
}
module.exports={transportPatch};
if(require.main===module)require('node:fs').writeFileSync(process.argv[3],transportPatch(require('node:fs').readFileSync(process.argv[2],'utf8')),{flag:'wx'});
