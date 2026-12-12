const {Pool}=require('pg'),assert=require('node:assert/strict'),{randomUUID}=require('node:crypto');
require('node:test')('four seats commit atomically once, reject conflicts and non-server roles',async t=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 const db=new Pool();t.after(()=>db.end());
 await db.query(`create table afp_mode_matches(id uuid primary key default gen_random_uuid(),mode_id text,server_room_id text unique,status text,protocol_version int,build_id text,verified boolean,result_json jsonb,finished_at timestamptz);
 create table afp_mode_match_players(match_id uuid references afp_mode_matches(id),user_id uuid,seat smallint,primary key(match_id,user_id),unique(match_id,seat));`);
 await db.query(require('node:fs').readFileSync(__dirname+'/result.sql','utf8'));
 const room=randomUUID(),players=Array.from({length:4},()=>randomUUID());
 const send=(winner='A',roster=players)=>db.query('select afp_four_result($1,$2,$3) ok',[room,roster,winner]);
 const retries=await Promise.all(Array.from({length:8},()=>send()));
 assert.equal(retries.filter(r=>r.rows[0].ok).length,1);
 await assert.rejects(send('B'),/conflicting/);
 await assert.rejects(send('A',players.toReversed()),/conflicting/);
 await assert.rejects(send('A',players.slice(1)),/invalid/);
 assert.equal((await db.query('select * from afp_mode_match_players')).rowCount,4);
 assert.equal((await db.query("select has_function_privilege('authenticated','afp_four_result(uuid,uuid[],text)','execute') ok")).rows[0].ok,false);
});
