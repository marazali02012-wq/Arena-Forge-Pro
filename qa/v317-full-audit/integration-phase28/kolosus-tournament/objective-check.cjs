'use strict';
// A consistency gate for client-relayed snapshots, NOT independent combat authority.
const number=(v,min,max)=>typeof v==='number'&&Number.isFinite(v)&&v>=min&&v<=max;
function objective(state){
 const o=state?.colossus;
 if(!o||!number(state.elapsed,0,181)||!number(o.hp,0,1000)||o.maxHp!==1000||!number(o.control,-100,100)||![null,'ally','enemy'].includes(o.owner)||!number(o.x,.18,.82)||!o.score||!number(o.score.ally,0,100)||!number(o.score.enemy,0,100)||!Number.isSafeInteger(o.pulse)||o.pulse<0||![1,2,3].includes(o.phase))return null;
 return {elapsed:state.elapsed,hp:o.hp,maxHp:o.maxHp,control:o.control,owner:o.owner,x:o.x,ally:o.score.ally,enemy:o.score.enemy,pulse:o.pulse,phase:o.phase};
}
function observe(room,state){
 const v=objective(state);if(!v)return 'colossus_invalid_snapshot';
 const previous=room.ktObjective;
 if(previous){
  if(v.elapsed+1e-6<previous.elapsed||v.pulse<previous.pulse||v.ally+1e-6<previous.ally||v.enemy+1e-6<previous.enemy)return 'colossus_reversed_progress';
  const gain=v.ally-previous.ally+v.enemy-previous.enemy;
  if(gain>1.15*Math.max(0,v.elapsed-previous.elapsed)+25*(v.pulse-previous.pulse)+.35)return 'colossus_score_without_progress';
 }
 // No initial score bound: first received snapshot can follow a network gap.
 room.ktObjective=v;
 return null;
}
function terminal(room,winnerSeat,reason){
 if(![0,1,2].includes(winnerSeat))return 'colossus_invalid_winner';
 if(/concede/.test(reason))return winnerSeat&&room.concedeFrom===(3-winnerSeat)?null:'colossus_concede_not_observed';
 if(reason!=='objective')return 'colossus_invalid_reason';
 const v=room.ktObjective;
 if(!v||!room.finalSnapshotSeq)return 'colossus_final_missing';
 // Match exact engine priority: first check ally reaching 100, then enemy;
 // timeout compares raw (not rounded) scores.
 if(v.ally===100||v.enemy===100)return winnerSeat===(v.ally===100?1:2)?null:'colossus_score_winner_mismatch';
 if(v.elapsed<179.5)return 'colossus_early_finish';
 const expected=v.ally===v.enemy?0:v.ally>v.enemy?1:2;
 return winnerSeat===expected?null:'colossus_score_winner_mismatch';
}
module.exports={objective,observe,terminal};
