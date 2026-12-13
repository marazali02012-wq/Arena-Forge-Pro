'use strict';
// Run ONLY with the pinned Duet checkout and fresh-pg.sh (private disposable PostgreSQL).
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {test}=require('node:test'),{createHash,randomUUID}=require('node:crypto'),{createRequire}=require('node:module');
const {patch}=require('./patch.cjs');
const E=process.env;
if(E.AFP_DISPOSABLE_DB!=='yes'||!/^\/[a-zA-Z0-9_./-]+\/afp-pg\.[a-zA-Z0-9]{8}$/.test(E.PGHOST||'')||E.PGPORT!=='55432'||E.PGUSER!=='postgres'||E.PGDATABASE!=='afp_qa'||E.PGSERVICE||E.PGHOSTADDR)throw Error('disposable socket-only PostgreSQL required');
const root=path.resolve(E.AFP_DUET_ROOT||'.'),dir=path.join(root,'sunucu','kolosus');
function exact(file,pin){const b=fs.readFileSync(file);assert.equal(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex'),pin,'source changed: '+file);return b.toString()}
const rngPath=path.join(root,'sunucu','headless','rng-split.cjs');
exact(rngPath,'3e702c2d6acb7e5fbe982a2a1ff63de59d135e9f');
const resultSql=exact(path.join(dir,'result.sql'),'3ff3ddc58af45dc5bcc1c6bf17b3c881b51e26f8');
const pgSql=patch('pg327.sql',fs.readFileSync(path.join(dir,'pg327.sql'),'utf8'));
const pgJs=patch('pg327.cjs',fs.readFileSync(path.join(dir,'pg327.cjs'),'utf8'));
const req=createRequire(path.join(dir,'pg327.cjs')),m={exports:{}};
new Function('require','module',pgJs)(req,m);
const {postgresJournal}=m.exports,{engineId}=req('../headless/rng-split.cjs');
const {Pool}=req('pg');
const PIN='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b';
const configs=[{AFP_RNG_SPLIT:'0'},{AFP_REFEREE_ENGINE:'vm',AFP_RNG_SPLIT:'0'},{},{AFP_REFEREE_ENGINE:'vm'}];
const ids=configs.map(e=>engineId(PIN,e,e.AFP_REFEREE_ENGINE==='vm'));
test('actual PostgreSQL: four pins, cross-pin refusal, ACL, replay and concurrent terminal settlement',async t=>{
 const pool=new Pool({host:E.PGHOST,port:55432,user:'postgres',database:'afp_qa',max:4});t.after(()=>pool.end());
 const q=(...args)=>pool.query(...args);
 const target=(await q("select inet_server_addr() is null as local_socket,current_database() as db,current_user as usr,to_regclass('public.afp_running_four') as journal,to_regclass('public.afp_mode_matches') as ledger")).rows[0];
 assert.deepEqual(target,{local_socket:true,db:'afp_qa',usr:'postgres',journal:null,ledger:null});
 await q(`create role anon nologin;create role authenticated nologin;create role service_role nologin;
 create table public.afp_mode_matches(id uuid primary key default gen_random_uuid(),mode_id text,server_room_id text unique,status text,protocol_version int,build_id text,verified boolean,result_json jsonb,finished_at timestamptz);
 create table public.afp_mode_match_players(match_id uuid references public.afp_mode_matches(id),user_id uuid,seat smallint,primary key(match_id,user_id),unique(match_id,seat));`);
 await q(resultSql);await q(pgSql);
 for(const role of ['anon','authenticated','service_role']){
  const a=(await q("select has_function_privilege($1,'public.afp_journal_four(text,uuid,integer,text,text)','execute') as exec,has_table_privilege($1,'public.afp_running_four','select,insert,update,delete') as direct",[role])).rows[0];
  assert.deepEqual(a,{exec:role==='service_role',direct:false});
 }
 const rpc=async(role,args)=>{const c=await pool.connect();try{await c.query('begin');await c.query('set local role '+role);const a=await c.query('select public.afp_journal_four($1,$2,$3,$4,$5) a',[args.p_op,args.p_room,args.p_seq,args.p_data,args.p_hash]);await c.query('commit');return {data:a.rows[0].a}}catch(e){await c.query('rollback');throw e}finally{c.release()}};
 const admin={rpc:(name,args)=>{assert.equal(name,'afp_journal_four');return rpc('service_role',args)}};
 for(const role of ['anon','authenticated'])await assert.rejects(rpc(role,{p_op:'load',p_room:null,p_seq:0,p_data:null,p_hash:null}),/permission denied/);
 const users=Array.from({length:4},()=>randomUUID()),setup={users,seed:45,profiles:null};
 for(const bad of [null,PIN+':bogus',PIN+':rng2:vm-sim',PIN+':vm-sim:vm-sim'])await assert.rejects(admin.rpc('afp_journal_four',{p_op:'open',p_room:randomUUID(),p_seq:0,p_data:JSON.stringify(setup),p_hash:bad}),/invalid_room/);
 for(const [i,env] of configs.entries()){
  const id=randomUUID(),j=await postgresJournal(admin,env);await j.begin(id,setup);
  await j.record(id,[1,null,[]],{tick:1});
  const saved=(await q('select room,pin,seq,digest,commands from public.afp_running_four')).rows[0];
  assert.equal(saved.room,id);assert.equal(saved.pin,ids[i]);assert.equal(saved.seq,1);
  for(const [k,other] of configs.entries())if(k!==i)await assert.rejects(postgresJournal(admin,other),/invalid_journal/);
  assert.deepEqual((await q('select room,pin,seq,digest,commands from public.afp_running_four')).rows,[saved]);
  const recovery=await postgresJournal(admin,env),event=recovery.rooms()[0].events[0];
  await assert.rejects(recovery.record(id,[1,null,[]],{tick:2},event.digest),/mismatch/);
  await recovery.record(id,[1,null,[]],{tick:1},event.digest);
  await recovery.record(id,[1,null,[]],{tick:2});
  await assert.rejects(j.record(id,[1,null,[]],{tick:2}),/stale/);
  const competitor=await postgresJournal(admin,env);
  await assert.rejects(recovery.commit(id,users.toReversed(),'A'),/roster/);
  const race=await Promise.allSettled([recovery.commit(id,users,'A'),competitor.commit(id,users,'B')]);
  assert.equal(race.filter(x=>x.status==='fulfilled').length,1);
  assert.equal((await q('select count(*)::int n from public.afp_running_four')).rows[0].n,0);
  const result=(await q('select id,result_json from public.afp_mode_matches where server_room_id=$1',[id])).rows;
  assert.equal(result.length,1);assert.ok(['A','B'].includes(result[0].result_json.winner));
  assert.deepEqual((await q('select user_id from public.afp_mode_match_players where match_id=$1 order by seat',[result[0].id])).rows.map(r=>r.user_id),users);
  await assert.rejects((await postgresJournal(admin,env)).begin(id,setup),/invalid_room/);
 }
 assert.equal((await q('select count(*)::int n from public.afp_mode_matches')).rows[0].n,4);
 assert.equal((await q('select count(*)::int n from public.afp_mode_match_players')).rows[0].n,16);
});
