'use strict';
// Optional isolated layer, not a production deployment.
function wireJournal(source,wire){
 const base=wire(source);if(base.edits.length!==45)throw Error('unexpected_base');
 let candidate=base.source;const edits=[];
 function edit(a,b){if(candidate.split(a).length!==2)throw Error('journal_anchor');candidate=candidate.replace(a,b);edits.push([a,b]);}
 edit("const KT_ENABLED = process.env.AFP_KOLOSUS_TOURNAMENT_QA === '1';", "const KT_ENABLED = process.env.AFP_KOLOSUS_TOURNAMENT_QA === '1';\nconst ktJournal=KT_ENABLED?require('./kolosus-tournament/action-journal.cjs').createJournal():null;");
 edit("      room.status = 'started'; room.startAtMs = startAt; room.seed = seed;", "      if(room.tournamentId&&!ktJournal?.begin(room,seed,startAt).ok){markRoomAborted(room,'tournament_journal_start_failed');return;}\n      room.status = 'started'; room.startAtMs = startAt; room.seed = seed;");
 edit("    room.actionSeq++;\n    for (const peer of peers) relayAction(room, peer, { roomId: room.id, modeId: room.modeId, seq: room.actionSeq, seat: own.seat, fromSeat: own.seat, actionType, payload: clean });", "    const frame={roomId:room.id,modeId:room.modeId,seq:room.actionSeq+1,seat:own.seat,fromSeat:own.seat,actionType,payload:clean};\n    if(room.tournamentId&&!ktJournal?.append(room,frame,now).ok){finishRoom(room,{kind:'disputed',reason:'tournament_journal_incomplete'});return;}\n    room.actionSeq++;\n    for (const peer of peers) relayAction(room, peer, frame);");
 edit("  const endedAt = Date.now();\n  room.finishedUntil", "  const endedAt = Date.now();\n  if(room.tournamentId)room.ktActionJournal=ktJournal?.seal(room,outcome,endedAt)||null;\n  room.finishedUntil");
 return {source:candidate,edits:[...base.edits,...edits]};
}
module.exports={wireJournal};
