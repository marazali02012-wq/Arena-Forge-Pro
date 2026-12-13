'use strict';
const {test}=require('node:test'),assert=require('node:assert/strict'),{randomUUID}=require('node:crypto');
const {postgresJournal}=require('./pg327.cjs');
test('service-only compact recovery, stale writer, ordered seats, atomic result',async t=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 assert.match(process.env.PGHOST,/^\/tmp\/afp-pg\./);
 const pool=new(require('pg').Pool)();
 t.after(()=>pool.end());
 const query=(...args)=>pool.query(...args);
 await query(`create role anon;create role authenticated;create role service_role;
 create table afp_mode_matches(id uuid primary key default gen_random_uuid(),mode_id text,server_room_id text unique,status text,protocol_version int,build_id text,verified boolean,result_json jsonb,finished_at timestamptz);
 create table afp_mode_match_players(match_id uuid references afp_mode_matches(id),user_id uuid,seat smallint,primary key(match_id,user_id),unique(match_id,seat));`);
 for(const file of ['result','pg327'])await query(require('node:fs').readFileSync(__dirname+'/'+file+'.sql','utf8'));
 for(const role of ['anon','authenticated','service_role']){
   const row=(await query("select has_function_privilege($1,'afp_journal_four(text,uuid,integer,text,text)','execute') ok,has_table_privilege($1,'afp_running_four','select,insert,update,delete') direct",[role])).rows[0];
   assert.equal(row.ok,role==='service_role');assert.equal(row.direct,false);
 }
 const admin={async rpc(name,args){
   assert.equal(name,'afp_journal_four');
   return {data:(await query('select afp_journal_four($1,$2,$3,$4,$5) a',Object.values(args))).rows[0].a};
 }};
 const users=Array.from({length:4},()=>randomUUID()),id=randomUUID(),setup={users,seed:45,profiles:null};
 const first=await postgresJournal(admin);
 await first.begin(id,setup);
 const inputs=[[0,null,[]],[1,null,[]],[0,[2,{lane:1,cardId:8}],[]],[1,null,[3]]];
 for(const [i,input] of inputs.entries())await first.record(id,input,{i});
 const after=await postgresJournal(admin);
 const saved=after.rooms()[0];
 assert.deepEqual(saved.events.map(e=>JSON.parse(e.input)),inputs);
 assert.deepEqual(saved.users,users);
 await assert.rejects(after.record(id,inputs.at(-1),{i:8},saved.events.at(-1).digest),/mismatch/);
 await after.record(id,inputs.at(-1),{i:3},saved.events.at(-1).digest);
 await after.record(id,[1,null,[]],{i:4});
 await assert.rejects(first.record(id,[1,null,[]],{i:4}),/stale/);
 await assert.rejects(after.commit(id,users.toReversed(),'A'),/roster/);
 await assert.rejects(after.commit(id,users,'invalid'),/invalid_four_result/);
 assert.equal((await postgresJournal(admin)).rooms().length,1);
 const race=await postgresJournal(admin);
 const results=await Promise.allSettled([after.commit(id,users,'A'),race.commit(id,users,'B')]);
 assert.equal(results.filter(x=>x.status==='fulfilled').length,1);
 assert.equal((await postgresJournal(admin)).rooms().length,0);
 assert.equal((await query('select * from afp_mode_matches')).rowCount,1);
 assert.deepEqual((await query('select user_id from afp_mode_match_players order by seat')).rows.map(r=>r.user_id),users);
 await assert.rejects((await postgresJournal(admin)).begin(id,setup),/invalid_room/);
});
