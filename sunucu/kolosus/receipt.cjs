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
 ) STRICT;
 CREATE TABLE IF NOT EXISTS delivered_results(
   match_id TEXT PRIMARY KEY REFERENCES colossus_results(match_id), sent_at INTEGER NOT NULL
 ) STRICT;`);
 const add=db.prepare('INSERT INTO colossus_results VALUES (?,?,?) ON CONFLICT(match_id) DO NOTHING');
 const find=db.prepare('SELECT players,winner FROM colossus_results WHERE match_id=?');
 // Bounded batches rotate past failed receipts; count the whole durable backlog.
 const batch=db.prepare(`SELECT r.rowid AS receipt_rowid,r.* FROM colossus_results r WHERE r.rowid>? AND r.rowid<=? AND NOT EXISTS
   (SELECT 1 FROM delivered_results d WHERE d.match_id=r.match_id) ORDER BY r.rowid LIMIT 32`);
 const countPending=db.prepare(`SELECT count(*) AS n FROM colossus_results r WHERE NOT EXISTS
   (SELECT 1 FROM delivered_results d WHERE d.match_id=r.match_id)`);
 const lastRow=db.prepare('SELECT coalesce(max(rowid),0) AS n FROM colossus_results');
 let cursor=0,upper=0;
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
   async deliver(client){
     if(cursor===0)upper=lastRow.get().n;
     let pending=batch.all(cursor,upper);
     if(!pending.length&&cursor!==0){cursor=0;upper=lastRow.get().n;pending=batch.all(cursor,upper);}
     let delivered=0;
     for(const r of pending){
       cursor=r.receipt_rowid;
       try{
         const {data,error}=await client.rpc('afp_four_result',{
           p_room:r.match_id,p_players:JSON.parse(r.players),p_winner:r.winner});
         if(error||typeof data!=='boolean')continue;
         delivered+=db.prepare('INSERT OR IGNORE INTO delivered_results VALUES(?,?)').run(r.match_id,Date.now()).changes;
       }catch{ /* Retry after transport failure without dropping the receipt. */ }
     }
     if(pending.length<32||cursor>=upper)cursor=0;
     return {delivered,pending:countPending.get().n};
   },
   close(){db.close()}
 };
}
module.exports={openJournal};
