'use strict';
// Separate QA layer, save sealed journal at finish. No midmatch crash recovery.
function wireDurableJournal(source,wire,wireJournal){
 const base=wireJournal(source,wire);if(base.edits.length!==49)throw Error('unexpected_base');
 let candidate=base.source;const edits=[];
 function edit(a,b){if(candidate.split(a).length!==2)throw Error('journal_storage_anchor');candidate=candidate.replace(a,b);edits.push([a,b]);}
 edit("const ktJournal=KT_ENABLED?require('./kolosus-tournament/action-journal.cjs').createJournal():null;","const ktJournal=KT_ENABLED?require('./kolosus-tournament/action-journal.cjs').createJournal():null;\nconst ktJournalStore=KT_ENABLED?require('./kolosus-tournament/journal-store.cjs').createJournalStore(adminClient):null;");
 edit("  if(room.tournamentId)room.ktActionJournal=ktJournal?.seal(room,outcome,endedAt)||null;","  if(room.tournamentId){room.ktActionJournal=ktJournal?.seal(room,outcome,endedAt)||null;\n    // No delay to the match verdict. No mutation retry after an unknown reply.\n    room.ktJournalPersist=ktJournalStore.save(room.ktActionJournal).then(r=>{room.ktJournalReceipt=r;return r;});\n  }");
 return {source:candidate,edits:[...base.edits,...edits]};
}
module.exports={wireDurableJournal};
