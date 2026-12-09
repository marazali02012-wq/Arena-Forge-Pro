'use strict';
// Isolated H10 ingress. Card selection is not a spawn or a receipt for damage.
// Only a future authoritative simulation may read and acknowledge this queue.
const fields=new Set(['type','seq','cardId','lane','x']);
function createCardIntake(room,match,{capacity=32}={}){
  if(!Number.isSafeInteger(capacity)||capacity<1||capacity>256)throw new RangeError('invalid capacity');
  const no=code=>({ok:false,code});
  const pending=[],last=new Map();
  let order=0;
  const active=()=>match.read().phase==='active';
  function submit(id,generation,raw){
    if(!active())return no('not_active');
    const player=room.checkConnection(id,generation);
    if(!player.ok)return player;
    if(!raw||typeof raw!=='object'||Array.isArray(raw)||Object.keys(raw).some(k=>!fields.has(k)))return no('invalid_card_action');
    const {type,seq,cardId,lane}=raw,x=raw.x??null;
    if(type!=='playCard'||!Number.isSafeInteger(seq)||seq<1||
       !Number.isSafeInteger(cardId)||cardId<1||cardId>12||![0,1,2].includes(lane)||
       (x!==null&&(!Number.isFinite(x)||x<.035||x>.52)))return no('invalid_card_action');
    const {seat,team}=player,prev=last.get(seat),previousSeq=prev?.seq??0;
    if(seq<previousSeq)return no('old_sequence');
    if(seq===previousSeq){
      if(prev.cardId!==cardId||prev.lane!==lane||prev.x!==x)return no('sequence_conflict');
      return {ok:true,order:prev.order,duplicate:true};
    }
    if(seq!==previousSeq+1)return no('sequence_gap');
    if(pending.length>=capacity)return no('queue_full');
    const action={order:++order,seat,team,seq,cardId,lane,x};
    pending.push(action);last.set(seat,action);
    return {ok:true,order:action.order};
  }
  function peek(){return active()&&pending.length?{...pending[0]}:null;}
  function ack(id){
    if(!active()||!pending.length||pending[0].order!==id)return false;
    pending.shift();return true;
  }
  return {submit,peek,ack};
}
module.exports={createCardIntake};
