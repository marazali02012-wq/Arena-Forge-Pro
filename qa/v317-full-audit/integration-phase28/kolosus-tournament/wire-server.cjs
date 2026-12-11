'use strict';
// Local/private QA builder only. Does not contain or publish the source server.
function wire(source){
 const edits=[];
 function edit(from,to){if(source.split(from).length!==2)throw Error('anchor_mismatch:'+from.slice(0,100));source=source.replace(from,to);edits.push([from,to]);}
 edit("const joiningUsers = new Set();",`const joiningUsers = new Set();
// Isolated, default-off Kolosus routing; no payout or trusted result promotion.
const KT_ENABLED = process.env.AFP_KOLOSUS_TOURNAMENT_QA === '1';
const ktRouting = KT_ENABLED ? require('./kolosus-tournament/room-routing.cjs').createRouting({
  store: require('./kolosus-tournament/binding.cjs').createStore(adminClient),
  isOpen: ws => ws.readyState === WebSocket.OPEN,
  isBusy: uid => [...waitingQueues.values()].some(q=>q.some(e=>e.user.id===uid)) ||
    [...activeRooms.values()].some(r=>!['finished','aborted'].includes(r.status)&&r.clients.has(uid)),
  openRoom: x => createMatchedRoom('colossus',x.players,x),
  notify: (ws,type,payload) => send(ws,type,payload),
  ttlMs: QUEUE_TTL_MS
}) : null;`);
 edit("const guildApi = createGuildHandler(authClient, adminClient);",`const guildApi = createGuildHandler(authClient, adminClient);
const ktApi = KT_ENABLED ? require('./kolosus-tournament/queue-api.cjs').createApi({
  store:require('./kolosus-tournament/queue-api.cjs').queueStore(adminClient),authenticate,json
}) : null;`);
 edit("const server = http.createServer((req, res) => {",`const server = http.createServer((req, res) => {
  if(ktApi && req.url?.startsWith('/api/v1/kolosus/')){
    void ktApi(req,res).catch(()=>{if(!res.headersSent)json(res,503,{error:'tournament_unavailable'});else res.end();});return;
  }`);
 edit("async function createMatchedRoom(modeId, players) {\n  const roomId = crypto.randomUUID();",`async function createMatchedRoom(modeId, players, tournament = null) {
  const roomId = tournament ? tournament.matchId : crypto.randomUUID();
  if(tournament && (!KT_ENABLED || modeId!=='colossus' || players.length!==2 ||
    activeRooms.has(roomId) || players.some(p=>p.user.isGuest || p.ws.readyState!==WebSocket.OPEN))) throw new Error('tournament_room_unavailable');`);
 edit("  const recordId = await persistRoom(modeId, roomId, players);\n  const room = {",`  const recordId = await persistRoom(modeId, roomId, players);
  if(tournament && (!recordId || players.some(p=>p.ws.readyState!==WebSocket.OPEN))){
    if(recordId) await adminClient.from('afp_mode_matches').update({status:'aborted'}).eq('id',recordId);
    throw new Error('tournament_room_persistence_or_socket_failed');
  }
  const room = {
    ...(tournament ? {tournamentId:tournament.tournamentId,tournamentRound:tournament.round}:{}),`);
 edit("  activeRooms.set(roomId, room);\n}\nasync function joinQueue", "  activeRooms.set(roomId, room);\n  return room;\n}\nasync function joinQueue");
 edit("  if (!BATTLE_MODES.has(modeId)) throw new Error('online_battle_not_supported_for_mode');",`  const ktRequested = KT_ENABLED && modeId==='colossus' && typeof hello.tournamentMatchId==='string' && hello.tournamentMatchId.length>0;
  if (!BATTLE_MODES.has(modeId) && !ktRequested) throw new Error('online_battle_not_supported_for_mode');`);
 edit("    if (alreadyQueued || alreadyInRoom) throw new Error('account_already_in_queue_or_match');",`    if (alreadyQueued || alreadyInRoom || ktRouting?.hasAccount(user.id)) throw new Error('account_already_in_queue_or_match');
    if(ktRequested){
      if(user.isGuest) throw new Error('authenticated_account_required');
      if(ws.readyState!==WebSocket.OPEN) throw new Error('socket_closed_before_queue');
      ws.userId=user.id;ws.modeId=modeId;ws.buildId=hello.buildId;ws.partySize=2;ws.isAlive=true;ws.canRejoin=hello.rejoin===1;
      try{
        const state=await ktRouting.join(user,ws,hello.tournamentMatchId);
        if(state.status==='waiting')send(ws,'queue_waiting',{modeId,queueSize:1,partySize:2,distinctUsers:1,queueTimeoutMs:QUEUE_TTL_MS});
      }catch(error){if(!ws.roomId){ws.userId=null;ws.modeId=null;}throw error;}
      return;
    }`);
 edit("    if (!BATTLE_MODES.has(room.modeId)) throw new Error('online_battle_not_supported_for_mode');",`    if (!BATTLE_MODES.has(room.modeId) && !(KT_ENABLED && room.modeId==='colossus' && room.tournamentId)) throw new Error('online_battle_not_supported_for_mode');`);
 edit("  if (room.isGuest) return none('unranked_guest');", `  if (room.tournamentId) return none('tournament_rewards_pending');
  if (room.isGuest) return none('unranked_guest');
  if (outcome.kind === 'consensus') {
    const reports = [...room.results.values()];
    const id = 'r1:' + room.id;
    if (reports.length !== 2 || reports.some(report => report.resultId !== id)) return none('terminal_unconfirmed');
    const conceded = outcome.winnerSeat > 0 && room.concedeFrom === 3 - outcome.winnerSeat &&
      reports.every(report => ['concede', 'opponent-concede'].includes(report.reason));
    if (!conceded) {
      const final = room.lastStateMsg?.state?.final;
      const reasons = room.modeId === 'flag' ? ['flags'] : ['portal', 'timeout', 'draw'];
      if (!reasons.includes(outcome.reason) || !room.finalSnapshotSeq || final?.matchId !== room.id ||
          final.resultId !== id || final.winnerSeat !== outcome.winnerSeat ||
          (outcome.reason === 'draw' && outcome.winnerSeat !== 0) ||
          (outcome.reason === 'portal' && outcome.winnerSeat === 0)) return none('terminal_unconfirmed');
    }
  }`);
 edit("if (message.type === 'cancel_queue') { removeFromQueue(ws);","if (message.type === 'cancel_queue') { ktRouting?.cancel(ws); removeFromQueue(ws);");
 edit("if (message.type === 'leave') { send(ws, 'left_room'","if (message.type === 'leave') { ktRouting?.cancel(ws); send(ws, 'left_room'");
 edit("if (helloTimeout) clearTimeout(helloTimeout); removeFromQueue(ws); removeFromRoom(ws);","if (helloTimeout) clearTimeout(helloTimeout); ktRouting?.cancel(ws); removeFromQueue(ws); removeFromRoom(ws);");
 edit("const queueExpiry = setInterval(() => {\n  const now = Date.now();","const queueExpiry = setInterval(() => {\n  ktRouting?.expire();\n  const now = Date.now();");
 edit("const KT_ENABLED = process.env.AFP_KOLOSUS_TOURNAMENT_QA === '1';", "const KT_ENABLED = process.env.AFP_KOLOSUS_TOURNAMENT_QA === '1';\nconst ktObjectiveCheck = KT_ENABLED ? require('./kolosus-tournament/objective-check.cjs') : null;");
 edit("    inspectState(room, state, now);", "    if(room.tournamentId){const problem=ktObjectiveCheck.observe(room,state);if(problem)markSuspect(room,1,problem);}\n    inspectState(room, state, now);");
 edit("    return finishRoom(room, consistent ? { kind: 'consensus', winnerSeat: a.winnerSeat, reason: a.reason || b.reason || 'reports_consistent' } : { kind: 'disputed', reason: 'reports_mismatch' });",`    if(consistent && room.tournamentId){
      const problem=room.suspect || ktObjectiveCheck.terminal(room,a.winnerSeat,a.reason);
      if(problem)return finishRoom(room,{kind:'disputed',reason:problem});
    }
    return finishRoom(room, consistent ? { kind: 'consensus', winnerSeat: a.winnerSeat, reason: a.reason || b.reason || 'reports_consistent' } : { kind: 'disputed', reason: 'reports_mismatch' });`);
 edit("const queueExpiry = setInterval(() => {", `const ktResultTimer = KT_ENABLED ? (() => {
  const {createResultReader,createResultPump,createTrophySettler}=require('./kolosus-tournament/verified-result-pump.cjs');
  const drain=createResultPump({
    store:require('./kolosus-tournament/binding.cjs').createStore(adminClient),
    reader:createResultReader(adminClient),
    settle:process.env.AFP_KOLOSUS_VERIFIED_TROPHIES_QA==='1'?createTrophySettler(adminClient):null,
    onError:()=>console.warn('[kolosus] verified transition retry needed')
  });
  const timer=setInterval(()=>{void drain().catch(()=>console.warn('[kolosus] verified result store unavailable'));},2000);
  timer.unref?.();
  return timer;
})() : null;
const queueExpiry = setInterval(() => {`);
 edit("function shutdown() { clearInterval(heartbeat); clearInterval(queueExpiry);", "function shutdown() { if(ktResultTimer)clearInterval(ktResultTimer); clearInterval(heartbeat); clearInterval(queueExpiry);");
 edit("function finalDigest(state) {", "function finalDigest(state, tournament = false) {");
 edit("  const raw = JSON.stringify(obj); let h = 0x811c9dc5;", "  if(tournament){const o=state.colossus;obj.k=o?[o.hp,o.maxHp,o.control,o.owner,o.x,o.score?.ally,o.score?.enemy,o.pulse,o.phase]:null;}\n  const raw = JSON.stringify(obj); let h = 0x811c9dc5;");
 edit("room.lastDigest = finalDigest(state);","room.lastDigest = finalDigest(state, !!room.tournamentId);");
 edit("  const recordId = await persistRoom(modeId, roomId, players);",`  if(tournament){
    const claim=await adminClient.rpc('afp_kt_candidate_claim_room',{p_tournament:tournament.tournamentId,p_match:roomId,p_players:players.map(p=>p.user.id)});
    if(claim.error || claim.data!==true)throw new Error('tournament_room_claim_denied');
  }
  const recordId = await persistRoom(modeId, roomId, players);`);
 // Tournament start must retain its durable record, even on permission errors.
 edit("  if (!room.recordId) return; // Unranked guest room: start without database persistence.", "  if (!room.recordId && room.tournamentId) throw new Error('tournament_start_record_required');\n  if (!room.recordId) return; // Unranked guest room: start without database persistence.");
 edit("      room.recordId = null; // Degrade to unranked; rewardDecision checks recordId.", "      if(room.tournamentId)throw new Error('tournament_start_persist_failed');\n      room.recordId = null; // Degrade to unranked; rewardDecision checks recordId.");
 edit("      const startAt = Date.now() + 3500;", "      let startAt = Date.now() + 3500;");
 edit("      catch (error) { room.status = 'aborted'; for (const peer of room.sockets) send(peer, 'server_error', { code: 'START_PERSIST_FAILED', message: error.message }); return; }", `      catch (error) {
        if(room.status==='ready')markRoomAborted(room,'battle_start_failed');
        else if(room.status==='aborted')dbUpdate(room,{status:'aborted'},'battle start reconciliation');
        for (const peer of room.sockets) send(peer, 'server_error', { code: 'START_PERSIST_FAILED', message: error.message }); return;
      }
      // The database await can overlap a close callback in every battle mode.
      if(room.status!=='ready'||activeRooms.get(room.id)!==room||(room.tournamentId&&!room.recordId)||room.clients.size!==2||
        room.sockets.length!==2||room.sockets.some(peer=>peer.readyState!==WebSocket.OPEN||room.clients.get(peer.userId)?.socket!==peer)){
        if(room.status==='ready')markRoomAborted(room,'battle_start_cancelled');
        else if(room.status==='aborted')dbUpdate(room,{status:'aborted'},'battle start reconciliation');
        return;
      }
      startAt=Date.now()+3500;`);
 // Rejoin must not install an already closed socket or accept an old owner.
 edit("  const user = await authenticate(m.accessToken);\n  const room = activeRooms.get(String(m.roomId || ''));", "  const user = await authenticate(m.accessToken);\n  if(ws.readyState!==WebSocket.OPEN)throw new Error('rejoin_socket_closed');\n  const room = activeRooms.get(String(m.roomId || ''));");
 edit("  if (p) { clearTimeout(p.timer); room.pending.delete(user.id); }", "  if (p) { clearTimeout(p.timer); room.pending.delete(user.id); }\n  if(old&&old!==ws){old.roomId=null;if(old.readyState===WebSocket.OPEN){try{old.terminate();}catch{}}}");
 edit("  const room = activeRooms.get(roomId); if (!room) return;\n  // 3.60.104:", "  const room = activeRooms.get(roomId); if (!room || room.clients.get(ws.userId)?.socket!==ws) return;\n  // 3.60.104:");
 edit("  const room = ws.roomId ? activeRooms.get(ws.roomId) : null;", "  const room = ws.roomId ? activeRooms.get(ws.roomId) : null;\n  if(room&&room.clients.get(ws.userId)?.socket!==ws)throw new Error('stale_room_socket');");
 // Keep the client protocol intact: the winner reports opponent-concede,
 // the loser reports concede. Neither is independently verified combat.
 edit("    if (state.final) room.finalSnapshotSeq = clientSeq;", `    if(state.final&&room.tournamentId){
      const f=state.final;
      const reasonOk=f.resultReason==='objective'||(f.resultReason==='opponent-concede'&&f.winnerSeat===1&&room.concedeFrom===2);
      if(f.matchId!==room.id||f.resultId!=='r1:'+room.id||f.decidedBySeat!==1||
        !reasonOk||f.finalSnapshotSeq!==clientSeq||
        ![0,1,2].includes(f.winnerSeat)||f.finalStateHash!==finalDigest(state,true)){
        markSuspect(room,1,'colossus_final_metadata_invalid');
        send(ws,'action_rejected',{roomId:room.id,code:'colossus_final_metadata_invalid'});return;
      }
      room.ktFinal={seq:clientSeq,winner:f.winnerSeat,id:f.resultId,hash:f.finalStateHash,reason:f.resultReason};
    }
    if (state.final) room.finalSnapshotSeq = clientSeq;`);
 edit("    room.results.set(ws.userId, { seat: own.seat, result, winnerSeat, selfConsistent: winnerSeat === derived,", `    if(room.tournamentId){
      const reason=message.resultReason,f=room.ktFinal;
      const identity=message.matchId===room.id&&message.resultId==='r1:'+room.id&&winnerSeat===derived;
      const exact=reason==='objective'&&f&&f.reason==='objective'&&message.finalSnapshotSeq===f.seq&&
        room.finalSnapshotSeq===f.seq&&winnerSeat===f.winner&&message.finalStateHash===f.hash&&f.hash===room.lastDigest;
      const observed=winnerSeat!==0&&room.concedeFrom===3-winnerSeat;
      const loss=observed&&reason==='concede'&&own.seat===room.concedeFrom&&message.finalSnapshotSeq===0&&message.finalStateHash==='';
      const win=observed&&reason==='opponent-concede'&&own.seat===winnerSeat;
      // Winner's local snapshot need not be the authority's snapshot on seat 2.
      // Concession is established by the actual server-observed action instead.
      if(!identity||(!exact&&!loss&&!win)){
        send(ws,'action_rejected',{roomId:room.id,code:'colossus_result_unbound'});return;
      }
    }
    room.results.set(ws.userId, { seat: own.seat, result, winnerSeat, selfConsistent: winnerSeat === derived,`);
 edit("    if(consistent && room.tournamentId){\n      const problem=room.suspect || ktObjectiveCheck.terminal(room,a.winnerSeat,a.reason);", `    if(consistent && room.tournamentId){
      const pairedConcede=(a.reason==='concede'&&b.reason==='opponent-concede')||(b.reason==='concede'&&a.reason==='opponent-concede');
      const problem=room.suspect || (a.reason!==b.reason&&!pairedConcede?'colossus_reason_mismatch':ktObjectiveCheck.terminal(room,a.winnerSeat,a.reason));
      // Preserve the existing unverified/unrewarded concession policy.
`);
 // Keep a pending reconnect's existing grace period ahead of result timeout.
 // Two valid reports can settle immediately; never create an extra grace window.
 edit("  if (!timedOut) {\n    if (!room.resultTimer)", "  if(room.pending?.size){if(room.resultTimer){clearTimeout(room.resultTimer);room.resultTimer=null;}return;}\n  if (!timedOut) {\n    if (!room.resultTimer)");
 edit("  room.pending.set(uid, { timer, since: Date.now(), outbox: [] });", "  room.pending.set(uid, { timer, since: Date.now(), outbox: [] });\n  if(room.resultTimer){clearTimeout(room.resultTimer);room.resultTimer=null;}");
 edit("  for (const peer of room.sockets) if (peer !== ws) send(peer, 'peer_rejoined', { roomId: room.id, modeId: room.modeId, seat });", "  for (const peer of room.sockets) if (peer !== ws) send(peer, 'peer_rejoined', { roomId: room.id, modeId: room.modeId, seat });\n  if(p&&room.status==='started'&&room.results.size===1&&!room.pending.size)settleResults(room,false);");
 // Never silently drop a command and then resume a corrupted simulation.
 edit("  if (p) { if (p.outbox.length < MAX_OUTBOX) p.outbox.push(payload); return; }", `  if (p) {
    if(p.outbox.length<MAX_OUTBOX)p.outbox.push(payload);
    else finishRoom(room,{kind:'disputed',reason:'rejoin_action_overflow'});
    return;
  }`);
 // Repeated concessions are not new gameplay actions and must not fill the queue.
 edit("    if (actionType === 'concede' && !room.concedeFrom) room.concedeFrom = own.seat;", `    if(room.finalSnapshotSeq){send(ws,'action_rejected',{roomId:room.id,code:'battle_finalized'});return;}
    if(actionType==='concede'&&room.concedeFrom)return;
    if (actionType === 'concede' && !room.concedeFrom) room.concedeFrom = own.seat;`);
 // A disputed terminal result must be retrievable during the existing TTL.
 edit("  room.finishedUntil = outcome.kind === 'consensus' ? endedAt + FINISHED_ROOM_TTL_MS : 0;", "  room.finishedUntil = outcome.kind === 'consensus'||outcome.reason==='rejoin_action_overflow' ? endedAt + FINISHED_ROOM_TTL_MS : 0;");
 // Lost mutation reply: read the existing receipt, never repeat the payout.
 edit("      settleAuthoritativeTrophies(room, winnerSeat, endedAt),", `      (async()=>{
        let settlement;
        try{settlement=await settleAuthoritativeTrophies(room,winnerSeat,endedAt);}
        catch{settlement={ok:false,reason:'rpc_error'};}
        if(settlement?.reason!=='rpc_error')return settlement;
        const draw=winnerSeat===0,winner=room.seats[draw?1:winnerSeat],loser=room.seats[draw?2:otherSeat(winnerSeat)];
        if(!winner||!loser||winner===loser)return settlement;
        try{
          const {data,error}=await adminClient.rpc('afp_trophy_candidate_read_receipt',{p_match_id:room.id,p_winner:winner,p_loser:loser,p_draw:draw});
          const valid=(entry,id)=>entry?.user_id===id&&Number.isInteger(entry.after)&&entry.after>=0&&entry.after<=20000&&Number.isInteger(entry.delta);
          if(!error&&data?.ok===true&&data.applied===false&&data.duplicate===true&&valid(data.winner,winner)&&valid(data.loser,loser)&&
            (draw?(data.winner.delta===0&&data.loser.delta===0):(data.winner.delta>=0&&data.loser.delta<=0)))return data;
        }catch{/* unavailable receipt: preserve the original failure */}
        return settlement;
      })(),`);
 // After the original settlement deadline, notify only with a read-only
 // duplicate receipt. The client's pending verdict keeps its existing wait.
 edit("function sendFinalVerdict(room, peer) {", `async function readLateTrophyReceipt(room,winnerSeat){
  const draw=winnerSeat===0,winner=room.seats[draw?1:winnerSeat],loser=room.seats[draw?2:otherSeat(winnerSeat)];
  if(!winner||!loser||winner===loser)return null;
  // Two bounded attempts, no mutation, no infinite timer or retry.
  for(let attempt=0;attempt<2;attempt++){
    if(attempt)await new Promise(resolve=>setTimeout(resolve,750));
    if(activeRooms.get(room.id)!==room||room.status!=='finished'||Date.now()>=room.finishedUntil)return null;
    let timer,data=null;
    try{
      const reply=await Promise.race([
        adminClient.rpc('afp_trophy_candidate_read_receipt',{p_match_id:room.id,p_winner:winner,p_loser:loser,p_draw:draw}),
        new Promise(resolve=>{timer=setTimeout(()=>resolve(null),1000);})
      ]);
      if(reply&&!reply.error)data=reply.data;
    }catch{}finally{if(timer)clearTimeout(timer);}
    const valid=(entry,id)=>entry?.user_id===id&&Number.isInteger(entry.after)&&entry.after>=0&&entry.after<=20000&&Number.isInteger(entry.delta);
    if(data?.ok===true&&data.applied===false&&data.duplicate===true&&valid(data.winner,winner)&&valid(data.loser,loser)&&
      (draw?(data.winner.delta===0&&data.loser.delta===0):(data.winner.delta>=0&&data.loser.delta<=0)))return data;
  }
  return null;
}
function sendFinalVerdict(room, peer) {`);
 edit("  const rewardBlock = decision.block ||", "  const lateReceiptPending=eligible&&TROPHY_AUTHORITY_ENABLED&&settlement?.reason==='settle_unavailable';\n  const rewardBlock = decision.block ||");
 edit("endedAt, trophyPending: !!trophy, ...(trophy ? { trophy } : {})", "endedAt, trophyPending: !!trophy||lateReceiptPending, ...(trophy ? { trophy } : {})");
 edit("  for (const peer of room.sockets) sendFinalVerdict(room, peer);\n}", `  for (const peer of room.sockets) sendFinalVerdict(room, peer);
  if(lateReceiptPending){
    const receipt=await readLateTrophyReceipt(room,winnerSeat);
    if(!receipt||activeRooms.get(room.id)!==room||room.status!=='finished'||Date.now()>=room.finishedUntil)return;
    for(const seat of [1,2]){
      const entry=seat===(winnerSeat||1)?receipt.winner:receipt.loser;
      const frame=room.verdict?.[seat];
      if(!frame||frame.type!=='battle_result'||frame.payload.rewardsEnabled!==false||frame.payload.trophy)continue;
      const trophy={roomId:room.id,matchId:room.id,authoritative:true,ok:true,applied:false,duplicate:true,delta:entry.delta,after:entry.after};
      frame.payload.trophy=trophy;
      frame.payload.rewardBlock=null;
      const peer=room.clients.get(room.seats[seat])?.socket;
      if(peer)send(peer,'trophy_update',trophy);
    }
    // Persisted result keeps the original settlement timeout classification.
    // Ledger remains the authoritative record; never issue a second payout.
  }
}`);
 return {source,edits};
}
module.exports={wire};
if(require.main===module){const fs=require('node:fs'),crypto=require('node:crypto');const bytes=fs.readFileSync(process.argv[2]);const blob=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');if(blob!=='324d891a17a559e8013bcda0c88279010cd46fa1')throw Error('wrong_private_server_source');const original=bytes.toString('utf8');const result=wire(original);let back=result.source;for(const [from,to] of [...result.edits].reverse()){if(back.split(to).length!==2)throw Error('reverse anchor');back=back.replace(to,from)}if(back!==original)throw Error('reverse mismatch');new Function(result.source);fs.writeFileSync(process.argv[3],result.source,{flag:'wx'});console.log('exact reverse and syntax PASS',result.edits.length);}
