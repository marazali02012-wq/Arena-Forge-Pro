'use strict';
// Isolated pre-start gate; never fill the existing authority table from client data.
function wireProfiles(source,wire,wireJournal,wireDurableJournal,wireRear){
 const base=wireRear(source,wire,wireJournal,wireDurableJournal);if(base.edits.length!==54)throw Error('unexpected_base');
 let candidate=base.source;const edits=[];
 function edit(a,b){if(candidate.split(a).length!==2)throw Error('profile_anchor');candidate=candidate.replace(a,b);edits.push([a,b]);}
 edit("      try { await markStarted(room); }",`      try {
        if(room.tournamentId){
          let timer;
          try{
            const reply=await Promise.race([
              adminClient.rpc('afp_kt_candidate_capture_profiles',{p_match:room.id,p_tournament:room.tournamentId,p_record:room.recordId}),
              new Promise(resolve=>{timer=setTimeout(()=>resolve(null),2500);})
            ]);
            if(!reply||reply.error||typeof reply.data!=='string'||!/^[0-9a-f]{64}$/.test(reply.data))throw Error('trusted_profile_unavailable');
            room.ktStartProfileHash=reply.data;
          }finally{if(timer)clearTimeout(timer);}
          if(room.status!=='ready'||activeRooms.get(room.id)!==room||!room.recordId||room.clients.size!==2||
            room.sockets.length!==2||room.sockets.some(peer=>peer.readyState!==WebSocket.OPEN||room.clients.get(peer.userId)?.socket!==peer)){
            if(room.status==='ready')markRoomAborted(room,'tournament_profile_start_cancelled');
            return;
          }
        }
        await markStarted(room);
      }`);
 return {source:candidate,edits:[...base.edits,...edits]};
}
module.exports={wireProfiles};
