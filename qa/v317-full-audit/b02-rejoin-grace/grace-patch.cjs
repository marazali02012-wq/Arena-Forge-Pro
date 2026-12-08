const assert=require('node:assert/strict');
const oldTimeout="  const only = reports[0];";
const newTimeout="  // A result timeout must not end a room during a promised reconnect window.\n  if (room.pending?.size > 0) return;\n  const only = reports[0];";
const oldRejoin="  for (const peer of room.sockets) if (peer !== ws) send(peer, 'peer_rejoined', { roomId: room.id, modeId: room.modeId, seat });";
const newRejoin="  for (const peer of room.sockets) if (peer !== ws) send(peer, 'peer_rejoined', { roomId: room.id, modeId: room.modeId, seat });\n  // The result timer may have elapsed during reconnect grace. Re-arm only if needed.\n  if (room.results.size === 1 && !room.resultTimer) settleResults(room, false);";
function once(s,a,b){assert.equal(s.split(a).length,2,'unique anchor');return s.replace(a,b)}
module.exports={oldTimeout,newTimeout,oldRejoin,newRejoin,once,apply:s=>once(once(s,oldTimeout,newTimeout),oldRejoin,newRejoin)};
