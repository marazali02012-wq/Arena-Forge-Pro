'use strict';
// Real PostgreSQL acceptance, NOT an actual combat or elapsed wall-time test.
// Run only in a fresh socket-only cluster using yayin/rc1/fresh-pg.sh.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {test}=require('node:test'),{randomUUID}=require('node:crypto'),{createRequire}=require('node:module');
const {patch,blob}=require('./rank-multi-patch.cjs');
const E=process.env;
if(E.AFP_DISPOSABLE_DB!=='yes'||!/^\/[a-zA-Z0-9_./-]+\/afp-pg\.[a-zA-Z0-9]{8}$/.test(E.PGHOST||'')||E.PGPORT!=='55432'||E.PGUSER!=='postgres'||E.PGDATABASE!=='rc1_rehearsal'||E.PGSERVICE||E.PGHOSTADDR)throw Error('disposable socket-only PostgreSQL required');
const dir=path.resolve(E.AFP_RC1_DIR||'sunucu/rc1');
const migrationFile=path.join(dir,'migration.cjs');
assert.equal(blob(fs.readFileSync(migrationFile,'utf8')),'35181029948004b968956d1a27f782f97c5ecd15');
assert.equal(blob(fs.readFileSync(path.join(dir,'../01_kupa_otorite.sql'),'utf8')),'4dd7441a477f6aec34b95fcb0fd8b4caad386b11');
const candidate=patch(fs.readFileSync(path.join(dir,'../duel/journal.sql'),'utf8'));
const req=createRequire(migrationFile),migration=req(migrationFile),{Pool}=req('pg');
const PIN='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b:vm-sim:rng2',digest='a'.repeat(64);
test('native ranked journal: baseline red, candidate payouts, races and rollback',async t=>{
 const db=new Pool({host:E.PGHOST,port:55432,user:'postgres',database:'rc1_rehearsal',max:8});t.after(()=>db.end());
 const q=(s,a)=>db.query(s,a);
 const target=(await q("select inet_server_addr() is null as local_socket,current_database() as db,current_user as usr,to_regclass('public.player_profiles') as profiles")).rows[0];
 assert.deepEqual(target,{local_socket:true,db:'rc1_rehearsal',usr:'postgres',profiles:null});
 await q(`create role anon nologin;create role authenticated nologin;create role service_role nologin;
 create schema auth;create function auth.uid() returns uuid language sql as $$select null::uuid$$;
 create table public.player_profiles(id uuid primary key default gen_random_uuid(),created_at timestamptz,user_id uuid unique,nickname text,level int,coins int,save_data jsonb);
 grant insert,update,delete on public.player_profiles to authenticated;
 create table public.afp_mode_matches(id uuid primary key default gen_random_uuid(),mode_id text not null,server_room_id text unique not null,status text,protocol_version int,build_id text not null,verified bool,result_json jsonb,created_at timestamptz,started_at timestamptz,finished_at timestamptz);
 create table public.afp_mode_match_players(match_id uuid,user_id uuid,seat smallint not null check(seat between 1 and 6),joined_at timestamptz,left_at timestamptz,unique(match_id,seat),primary key(match_id,user_id));
 create function public.afp__clean(text,integer) returns text language sql as $$select left(btrim(regexp_replace(coalesce($1,''),'[[:space:]]+',' ','g')),greatest(1,$2))$$;`);
 await q(migration('apply'));
 async function rpc(op,room,seq,data=null,hash=null,role='service_role'){
  const c=await db.connect();try{assert.ok(['service_role','anon','authenticated'].includes(role));await c.query('SET ROLE '+role);return (await c.query('select public.afp_journal_duel($1,$2,$3,$4,$5) n',[op,room,seq,data,hash])).rows[0].n}finally{try{await c.query('RESET ROLE')}finally{c.release()}}
 }
 async function accounts(scores=[100,100]){const users=[randomUUID(),randomUUID()];for(let i=0;i<2;i++){await q("insert into public.player_profiles(user_id,nickname,level,coins,save_data,server_managed) values($1,'qa',1,0,'{}',true)",[users[i]]);await q('insert into public.afp_player_trophies(user_id,trophies) values($1,$2)',[users[i],scores[i]])}return users}
 async function open(users,mode='arena'){const room=randomUUID();assert.equal(await rpc('open',room,0,JSON.stringify({users,mode,stage:[100,100]}),PIN),0);return room}
 const finish=(room,ticks,winner)=>rpc('finish',room,ticks,JSON.stringify({winner,captures:[0,0]}),digest);
 const counts=async room=>(await q('select (select count(*)::int from public.afp_mode_receipts where room=$1) receipts,(select count(*)::int from public.afp_trophy_ledger where match_id=$1) ranks,(select count(*)::int from public.afp_running_duel where room=$1::uuid) pending',[room])).rows[0];
 const ledger=async room=>(await q('select user_id,outcome,delta from public.afp_trophy_ledger where match_id=$1 order by user_id',[room])).rows;
 async function ticks(room,n){for(let i=0;i<n;i++)assert.equal(await rpc('step',room,i,null,digest),i+1)}
 // Reproduce original gap with real journal steps and real settlement; no rank rows.
 const base=await open(await accounts());await ticks(base,450);assert.equal(await finish(base,450,1),2);assert.deepEqual(await counts(base),{receipts:2,ranks:0,pending:0});
 // Replace ONLY the journal in this disposable DB. Existing trophy and mode functions remain exact.
 await q('BEGIN; DROP FUNCTION public.afp_journal_duel(text,uuid,integer,text,text); DROP TABLE public.afp_running_duel; COMMIT;');
 await q(candidate);
 for(const role of ['anon','authenticated'])await assert.rejects(rpc('load',null,null,null,null,role),/permission denied/);
 async function fixture(users,mode='arena',n=450,age=60,real=false){const room=await open(users,mode);if(real)await ticks(room,n);else await q('update public.afp_running_duel set seq=$2,digest=$3 where room=$1',[room,n,digest]); // DB-owner boundary fixture only
  await q("update public.afp_running_duel set started_at=clock_timestamp()-$2::int*interval '1 second' where room=$1",[room,age]);return room}
 // Distinct rooms settle independently; repeated finish for room A must not duplicate either ledger.
 const a=await accounts(),b=await accounts();const ra=await fixture(a,'arena',450,60,true),rb=await fixture(b);
 const race=await Promise.allSettled([finish(ra,450,1),finish(rb,450,2),finish(ra,450,1),finish(rb,450,2)]);
 assert.equal(race.filter(x=>x.status==='fulfilled'&&x.value===2).length,2);
 assert.equal(race.filter(x=>x.status==='rejected'&&/no rows|stale_journal/.test(String(x.reason))).length,2);
 for(const [room,users,w] of [[ra,a,0],[rb,b,1]]){assert.deepEqual(await counts(room),{receipts:2,ranks:2,pending:0});const entries=await ledger(room);assert.deepEqual(entries.find(x=>x.user_id===users[w]),{user_id:users[w],outcome:'win',delta:25});assert.deepEqual(entries.find(x=>x.user_id===users[1-w]),{user_id:users[1-w],outcome:'loss',delta:-20})}
 const draw=await fixture(await accounts());assert.equal(await finish(draw,450,0),2);assert.deepEqual((await ledger(draw)).map(x=>[x.outcome,x.delta]),[['draw',0],['draw',0]]);
 // Existing anti-farm limits: 449 persisted ticks, insufficient wall time, non-Arena, or mismatched trophies do not rank.
 for(const [mode,n,age,scores] of [['arena',449,60,[100,100]],['arena',450,10,[100,100]],['flag',450,60,[100,100]],['arena',450,60,[100,500]]]){const room=await fixture(await accounts(scores),mode,n,age);assert.equal(await finish(room,n,1),2);assert.deepEqual(await counts(room),{receipts:2,ranks:0,pending:0})}
 const pair=await accounts();for(let i=0;i<4;i++){const room=await fixture(pair);assert.equal(await finish(room,450,0),2);assert.deepEqual(await counts(room),{receipts:2,ranks:i<3?2:0,pending:0})}
 // Simulated conflicting existing rank ledger: candidate must roll back new mode receipts, keeping the journal.
 const conflictUsers=await accounts(),conflict=await fixture(conflictUsers);
 const prior=(await q("select public.afp_trophy_settle($1,$2,$3,false,clock_timestamp()-interval '60 seconds',clock_timestamp()) r",[conflict,conflictUsers[1],conflictUsers[0]])).rows[0].r;assert.equal(prior.ok,true);
 const priorRows=await ledger(conflict);await assert.rejects(finish(conflict,450,1),/native_rank_settlement_failed/);
 assert.deepEqual(await ledger(conflict),priorRows);assert.deepEqual(await counts(conflict),{receipts:0,ranks:2,pending:1});
});
