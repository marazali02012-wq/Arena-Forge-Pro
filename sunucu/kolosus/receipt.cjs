'use strict';
const {DatabaseSync}=require('node:sqlite');
// Single-host referee journal. No game client can write or request payouts.
function openJournal(path){
 const db=new DatabaseSync(path);
 db.exec(`PRAGMA busy_timeout=5000;
 CREATE TABLE IF NOT EXISTS colossus_results (
   match_id TEXT PRIMARY KEY NOT NULL,
   players TEXT NOT NULL,
   winner TEXT NOT NULL CHECK(winner IN ('A','B','draw'))
 ) STRICT;`);
 const add=db.prepare('INSERT INTO colossus_results VALUES (?,?,?) ON CONFLICT(match_id) DO NOTHING');
 const find=db.prepare('SELECT players,winner FROM colossus_results WHERE match_id=?');
 return {
   commit(matchId,players,winner){
     if(typeof matchId!=='string'||!matchId.trim()||players.length!==4||
        new Set(players).size!==4||!players.every(id=>typeof id==='string'&&id.trim()))throw Error('invalid roster');
     const roster=JSON.stringify(players);
     const applied=add.run(matchId,roster,winner).changes===1;
     const row=find.get(matchId);
     if(row.players!==roster||row.winner!==winner)throw Error('conflicting match receipt');
     return {matchId,winner,applied};
   },
   close(){db.close()}
 };
}
module.exports={openJournal};
