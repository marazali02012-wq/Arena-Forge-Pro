// Run after kolosus/result.test.cjs in a disposable PostgreSQL cluster.
const {test}=require('node:test'),assert=require('node:assert/strict');
const {randomUUID}=require('node:crypto');
const {openJournal}=require('../../kolosus/receipt.cjs');
test('batch overflow and lost PostgreSQL acknowledgement never duplicate a verdict',async t=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 const db=new(require('pg').Client)();
 await db.connect();
 t.after(()=>db.end());
 const journal=openJournal(':memory:');
 t.after(()=>journal.close());
 const rooms=Array.from({length:33},()=>randomUUID());
 const players=Array.from({length:4},()=>randomUUID());
 for(const room of rooms)journal.commit(room,players,'A');
 let lost=true;
 const client={async rpc(name,{p_room,p_players,p_winner}){
   assert.equal(name,'afp_four_result');
   const {rows}=await db.query('select afp_four_result($1,$2,$3) as data',[p_room,p_players,p_winner]);
   if(lost)throw Error('lost acknowledgement');
   return rows[0];
 }};
 assert.deepEqual(await journal.deliver(client),{delivered:0,pending:33});
 lost=false;
 assert.deepEqual(await journal.deliver(client),{delivered:1,pending:32});
 assert.deepEqual(await journal.deliver(client),{delivered:32,pending:0});
 const {rows}=await db.query('select count(distinct m.id)::int games,count(*)::int seats from afp_mode_matches m join afp_mode_match_players p on p.match_id=m.id where m.server_room_id=any($1)',[rooms]);
 assert.deepEqual(rows[0],{games:33,seats:132});
});
