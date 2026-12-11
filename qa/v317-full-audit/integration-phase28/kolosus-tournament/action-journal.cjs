'use strict';
// Process-local server-observed journal. No independent combat verdict.
function createJournal({maxActions=4608,maxChars=4000000}={}){
 const records=new WeakMap(),copy=x=>JSON.parse(JSON.stringify(x));
 const freeze=x=>{if(x&&typeof x==='object'&&!Object.isFrozen(x)){for(const v of Object.values(x))freeze(v);Object.freeze(x);}return x;};
 const fail=code=>({ok:false,code});
 function begin(room,seed,startAt){
  if(!room.tournamentId||room.modeId!=='colossus'||records.has(room)||!Number.isInteger(seed)||seed<1||seed>0xffffffff||!Number.isSafeInteger(startAt)||startAt<=0||!room.recordId)return fail('journal_invalid_start');
  const players=[1,2].map(seat=>{const uid=room.seats[seat],c=room.setups.get(uid);if(!uid||!c||c.userId!==uid)return null;return {seat,userId:uid,commander:{hero:c.hero,level:c.level,abilities:c.abilities,deck:c.deck,netRev:c.netRev}};});
  if(players.some(x=>!x)||players[0].userId===players[1].userId)return fail('journal_invalid_roster');
  const header=freeze(copy({version:1,mode:'colossus',tournamentId:room.tournamentId,matchId:room.id,recordId:room.recordId,seed,startAt,players}));
  const issues=new Set();if(players.some(x=>!Array.isArray(x.commander.deck)||x.commander.deck.length!==12))issues.add('incomplete_deck');
  records.set(room,{header,actions:[],chars:JSON.stringify(header).length,issues,lastAt:0,lastClientSeq:[0,0,0],sealed:null});return {ok:true};
 }
 function append(room,frame,receivedAt){
  const j=records.get(room);if(!j||j.sealed)return fail('journal_unavailable');
  if(frame.roomId!==j.header.matchId||frame.modeId!=='colossus'||frame.seq!==j.actions.length+1||![1,2].includes(frame.seat)||frame.fromSeat!==frame.seat||!Number.isSafeInteger(receivedAt)||receivedAt<0||!['playCard','castAbility','moveCommander','concede'].includes(frame.actionType))return fail('journal_invalid_action');
  const row=freeze(copy({seq:frame.seq,seat:frame.seat,receivedAt,actionType:frame.actionType,payload:frame.payload})),chars=JSON.stringify(row).length;
  if(j.actions.length>=maxActions||j.chars+chars>maxChars){j.issues.add('journal_capacity');return fail('journal_capacity');}
  if(receivedAt<j.header.startAt)j.issues.add('before_start');
  if(receivedAt<j.lastAt)j.issues.add('clock_regression');
  const net=row.payload?._net;
  if(!net||net.userId!==j.header.players[frame.seat-1].userId||net.matchId!==j.header.matchId||net.seat!==frame.seat||!Number.isSafeInteger(net.seq))j.issues.add('missing_client_sequence');
  else{if(net.seq!==j.lastClientSeq[frame.seat]+1)j.issues.add('client_sequence_gap_or_repeat');j.lastClientSeq[frame.seat]=net.seq;}
  j.lastAt=receivedAt;j.chars+=chars;j.actions.push(row);return {ok:true};
 }
 function seal(room,outcome,endedAt){
  const j=records.get(room);if(!j)return null;if(j.sealed)return j.sealed;
  if(room.actionSeq!==j.actions.length)j.issues.add('server_sequence_gap');
  if(!Number.isSafeInteger(endedAt)||endedAt<j.lastAt||endedAt<j.header.startAt)j.issues.add('invalid_terminal_clock');
  if(outcome.kind!=='consensus'||outcome.reason!=='objective')j.issues.add('non_objective_terminal');
  if(room.suspect)j.issues.add('suspect_room');
  j.sealed=freeze({header:j.header,actions:Object.freeze(j.actions.slice()),terminal:freeze(copy({endedAt,kind:outcome.kind,reason:outcome.reason,winnerSeat:outcome.winnerSeat??null})),issues:Object.freeze([...j.issues].sort()),verified:false,scope:'server_observed_peer_relay'});return j.sealed;
 }
 return Object.freeze({begin,append,seal});
}
module.exports={createJournal};
