'use strict';
// Preserve the original relay and only retain explicit deployment intent for isolated Kolosus.
// Rear card IDs/range pinned to AF264 and af350DragBehindEnemyXs in frozen HTML 80796...
function wireRear(source,wire,wireJournal,wireDurableJournal){
 const base=wireDurableJournal(source,wire,wireJournal);if(base.edits.length!==51)throw Error('unexpected_base');
 let candidate=base.source;const edits=[];
 function edit(a,b){if(candidate.split(a).length!==2)throw Error('rear_anchor:'+a);candidate=candidate.replace(a,b);edits.push([a,b]);}
 edit("function cleanAction(type, payload) {","function cleanAction(type, payload, tournament=false) {");
 edit("  const clean = { cardId: String(payload.cardId || '').slice(0, 48), heroType, lane, x: numIn(payload.x ?? 0.3, 0, 0.52, 'x'),","  const rear=tournament&&payload.deployMode==='behind-enemy';\n  if(tournament&&payload.deployMode!=='normal'&&!rear)throw new Error('invalid_deploy_mode');\n  if(rear&&!['af37_golge_suikastci','afn_toprak_yarici'].includes(heroType))throw new Error('invalid_rear_card');\n  const clean = { ...(tournament?{deployMode:rear?'behind-enemy':'normal'}:{}),cardId: String(payload.cardId || '').slice(0, 48), heroType, lane, x: numIn(payload.x ?? 0.3, rear?.13:0, rear?.87:.52, 'x'),");
 edit("    try { clean = cleanAction(actionType, message.payload || {}); }","    try { clean = cleanAction(actionType, message.payload || {},!!room.tournamentId); }");
 return {source:candidate,edits:[...base.edits,...edits]};
}
module.exports={wireRear};
