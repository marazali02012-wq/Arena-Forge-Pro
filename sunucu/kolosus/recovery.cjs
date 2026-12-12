'use strict';
const {DatabaseSync}=require('node:sqlite');
const {createHash}=require('node:crypto');
// Single writer on the same durable volume as the result outbox.
function recovery(path,pin){
 const db=new DatabaseSync(path);
 db.exec(`PRAGMA journal_mode=WAL; PRAGMA synchronous=FULL; PRAGMA foreign_keys=ON;
 CREATE TABLE IF NOT EXISTS running_rooms(id TEXT PRIMARY KEY,pin TEXT,setup TEXT) STRICT;
 CREATE TABLE IF NOT EXISTS room_inputs(n INTEGER PRIMARY KEY,id TEXT REFERENCES running_rooms ON DELETE CASCADE,input TEXT,digest TEXT) STRICT;
 CREATE INDEX IF NOT EXISTS room_order ON room_inputs(id,n);`);
 const clean=db.prepare('DELETE FROM running_rooms WHERE id IN (SELECT match_id FROM colossus_results)');
 const append=db.prepare('INSERT INTO room_inputs(id,input,digest) VALUES(?,?,?)');
 const inputs=db.prepare('SELECT input,digest FROM room_inputs WHERE id=? ORDER BY n');
 return {
   begin(id,setup){db.prepare('INSERT INTO running_rooms VALUES(?,?,?)').run(id,pin,JSON.stringify(setup))},
   clean:()=>clean.run(),
   rooms(){
     clean.run();
     return db.prepare('SELECT * FROM running_rooms').all().map(r=>{
       if(r.pin!==pin)throw Error('referee_version_mismatch');
       return {...JSON.parse(r.setup),id:r.id,events:inputs.all(r.id)};
     });
   },
   record(id,input,state,expected){
     const hash=createHash('sha256').update(JSON.stringify(state,(key,value)=>key==="snapshotSeq"?undefined:value)).digest('hex');
     if(expected!==undefined){
       if(hash!==expected)throw Error('referee_replay_mismatch');
     }else append.run(id,JSON.stringify(input),hash);
   }
 };
}
module.exports={recovery};
