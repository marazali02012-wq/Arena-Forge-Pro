'use strict';
const {assignment}=require('./binding.cjs');
// Server-only adapter for existing 2-seat room factory. No combat simulation,
// result settlement, or reward mutation. Integrator must guard ordinary queues
// with hasAccount(), and route close/expiry events into cancel()/expire().
function createRouting({store,isOpen,isBusy,openRoom,notify=()=>{},now=Date.now,ttlMs=60000}){
  const held=new Map(), pending=new Map(), consumed=new Set();
  function release(entry){if(held.get(entry.uid)===entry)held.delete(entry.uid);}
  function drop(entry){if(pending.get(entry.matchId)===entry)pending.delete(entry.matchId);release(entry);}
  function cancel(socket){for(const e of held.values())if(e.socket===socket){e.cancelled=true;if(e.phase==='waiting')drop(e);return true;}return false;}
  function expire(){for(const e of pending.values())if(e.phase==='waiting'&&(!isOpen(e.socket)||now()-e.at>=ttlMs)){drop(e);notify(e.socket,'queue_expired',{matchId:e.matchId});}}
  async function join(user,socket,matchId){
    const uid=user?.id;if(!uid||held.has(uid)||isBusy(uid))throw new Error('account_already_in_queue_or_match');
    const e={uid,user,socket,matchId,at:now(),phase:'checking',cancelled:false};held.set(uid,e);
    let rival=null;
    try{
      const a=await assignment(store,user,matchId);e.a=a;
      if(e.cancelled||!isOpen(socket)||isBusy(uid))throw new Error('assignment_unavailable');
      expire();if(consumed.has(matchId))throw new Error('match_already_opened');
      rival=pending.get(matchId);
      if(!rival){e.phase='waiting';pending.set(matchId,e);return {status:'waiting',matchId};}
      if(rival.phase!=='waiting'||rival.uid!==a.opponent||rival.a.opponent!==uid||rival.a.tournamentId!==a.tournamentId)throw new Error('assignment_mismatch');
      // Reserve both sockets before any further await, then reread durable state.
      rival.phase=e.phase='opening';
      const [aa,bb]=await Promise.all([assignment(store,e.user,matchId),assignment(store,rival.user,matchId)]);
      if(aa.opponent!==rival.uid||bb.opponent!==uid||aa.tournamentId!==a.tournamentId||bb.tournamentId!==a.tournamentId||[e,rival].some(x=>x.cancelled||!isOpen(x.socket)||isBusy(x.uid)))throw new Error('assignment_changed');
      // Stable bracket match ID is passed to the real room factory. No random opponent.
      // Opening is irreversible until durable reconciliation proves otherwise.
      consumed.add(matchId);
      const room=await openRoom({matchId,tournamentId:a.tournamentId,round:a.round,players:[rival,e].map(x=>({user:x.user,ws:x.socket})),partySize:2,rewardsEnabled:false});
      if(!room||room.id!==matchId)throw new Error('room_identity_mismatch');
      drop(rival);release(e);return {status:'opened',matchId};
    }catch(error){
      if(rival&&rival.phase==='opening'&&e.phase==='opening'){drop(rival);notify(rival.socket,'tournament_match_failed',{matchId});}
      drop(e);throw error;
    }
  }
  return {join,cancel,expire,hasAccount:uid=>held.has(uid)};
}
module.exports={createRouting};
