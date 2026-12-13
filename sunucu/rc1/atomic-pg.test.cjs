'use strict';
// Disposable PostgreSQL only. Run from the pinned Claude checkout using fresh-pg.sh.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {test}=require('node:test'),{createHash,randomUUID}=require('node:crypto'),{createRequire}=require('node:module');
const {generate}=require('./atomic-rollback.cjs');
const E=process.env;
if(E.AFP_DISPOSABLE_DB!=='yes'||!/^\/[a-zA-Z0-9_./-]+\/afp-pg\.[a-zA-Z0-9]{8}$/.test(E.PGHOST||'')||E.PGPORT!=='55432'||E.PGUSER!=='postgres'||E.PGDATABASE!=='rc1_rehearsal'||E.PGSERVICE||E.PGHOSTADDR)throw Error('disposable socket-only PostgreSQL required');
const dir=path.resolve(E.AFP_RC1_DIR||__dirname);
function exact(file,pin){const raw=fs.readFileSync(file);assert.equal(createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex'),pin,'source changed: '+file);return raw.toString('utf8')}
const migrationFile=path.join(dir,'migration.cjs');
exact(migrationFile,'2e0ee4bf4f7c2d913389d503a9360701a9b79253');
const trophy=exact(path.join(dir,'../01_kupa_otorite.sql'),'4dd7441a477f6aec34b95fcb0fd8b4caad386b11');
const guardFile=path.join(dir,'rc15-rollback-guard.cjs');
exact(guardFile,'06a432ef9fe66730166d56127c2919497f1fb53a');
const req=createRequire(migrationFile),migration=req(migrationFile),guard=req(guardFile),{Client}=req('pg');
const PIN='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b';
test('real PostgreSQL atomic rollback preserves journals on refusal and restores legacy data on success',async t=>{
 const c=new Client({host:E.PGHOST,port:55432,user:'postgres',database:'rc1_rehearsal'});await c.connect();t.after(()=>c.end());
 const q=(s,a)=>c.query(s,a);
 const target=(await q("select inet_server_addr() is null as local_socket,current_database() as db,current_user as usr,to_regclass('public.player_profiles') as profiles")).rows[0];
 assert.deepEqual(target,{local_socket:true,db:'rc1_rehearsal',usr:'postgres',profiles:null});
 await q(`create role anon nologin;create role authenticated nologin;create role service_role nologin bypassrls;
 create schema auth;create function auth.uid() returns uuid language sql as $$select null::uuid$$;
 create table public.player_profiles(id uuid primary key default gen_random_uuid(),created_at timestamptz,user_id uuid unique,nickname text,level int,coins int,save_data jsonb);
 grant insert,update,delete on public.player_profiles to authenticated;
 create table public.afp_mode_matches(id uuid primary key default gen_random_uuid(),mode_id text not null,server_room_id text unique not null,status text,protocol_version int,build_id text not null,verified bool,result_json jsonb,created_at timestamptz,started_at timestamptz,finished_at timestamptz);
 create table public.afp_mode_match_players(match_id uuid,user_id uuid,seat smallint not null check(seat between 1 and 6),joined_at timestamptz,left_at timestamptz,unique(match_id,seat),primary key(match_id,user_id));
 create function public.afp__clean(text,integer) returns text language sql as $$ select left(btrim(regexp_replace(coalesce($1,''),'[[:space:]]+',' ','g')),greatest(1,$2)) $$;`);
 await q(trophy);
 const users=Array.from({length:4},()=>randomUUID());
 await q("insert into public.player_profiles(user_id,nickname,level,coins,save_data) values($1,'legacy',4,7,'{\"credits\":7}')",[users[0]]);
 await q('insert into public.afp_player_trophies(user_id,trophies) values($1,25)',[users[0]]);
 const fingerprint=async()=>{const r=await q(guard.main(['fingerprint']));return r.find(x=>x.rows?.[0]?.rollback_fingerprint).rows[0].rollback_fingerprint};
 const baseline=await fingerprint();assert.match(baseline,/^[a-f0-9]{64}$/);
 await q(migration('apply'));
 const snapshot=async()=>{
  const f=(await q("select p.oid::regprocedure::text name,pg_get_functiondef(p.oid) def,p.proacl::text acl from pg_proc p where p.pronamespace='public'::regnamespace and p.proname like 'afp_%' order by name")).rows;
  const tables=(await q("select c.relname,c.relrowsecurity,c.relacl::text acl from pg_class c where c.relnamespace='public'::regnamespace and c.relkind in ('r','p') order by c.relname")).rows;
  const rows={};for(const {relname} of tables){assert.match(relname,/^[a-z_][a-z_0-9]*$/);rows[relname]=(await q('select coalesce(jsonb_agg(to_jsonb(t) order by to_jsonb(t)::text),\'[]\'::jsonb) r from public.'+relname+' t')).rows[0].r}
  return {f,tables,rows};
 };
 const refuse=async(digest,pattern)=>{const before=await snapshot();await assert.rejects(q(generate(dir,digest)),pattern);await q('rollback');assert.deepEqual(await snapshot(),before)};
 const duel=randomUUID(),four=randomUUID();
 await q("select public.afp_journal_duel('open',$1,0,$2,$3)",[duel,JSON.stringify({mode:'arena',users:users.slice(0,2),stage:[1,1]}),PIN+':vm-sim:rng2']);
 await refuse(baseline,/rc1_rollback_refused_running_match/);
 await q("select public.afp_journal_duel('abort',$1,null,null,null)",[duel]);
 await q("select public.afp_journal_four('open',$1,0,$2,$3)",[four,JSON.stringify({users}),PIN]);
 await refuse(baseline,/rc1_rollback_refused_running_match/);
 // Fixture-only cancellation. Never delete a live room.
 await q('delete from public.afp_running_four where room=$1',[four]);
 const wrong=baseline==='a'.repeat(64)?'b'.repeat(64):'a'.repeat(64);
 await refuse(wrong,/rc1_rollback_refused_baseline_changed/);
 await q('update public.afp_player_trophies set trophies=26 where user_id=$1',[users[0]]);
 await refuse(baseline,/rc1_rollback_refused_baseline_changed/);
 await q('update public.afp_player_trophies set trophies=25 where user_id=$1',[users[0]]);
 assert.equal(await fingerprint(),baseline);
 await q(generate(dir,baseline));
 assert.equal(await fingerprint(),baseline);
 const gone=(await q("select to_regclass('public.afp_running_duel') d,to_regclass('public.afp_running_four') f,to_regprocedure('public.afp_journal_duel(text,uuid,integer,text,text)') dr,to_regprocedure('public.afp_journal_four(text,uuid,integer,text,text)') fr,to_regprocedure('public.afp_native_finish(uuid,text,uuid[],integer,integer[],integer[])') finish")).rows[0];
 assert.deepEqual(gone,{d:null,f:null,dr:null,fr:null,finish:null});
 await q(migration('apply'));await q(fs.readFileSync(path.join(dir,'journal-readiness.sql'),'utf8'));
 assert.equal(await fingerprint(),baseline);
});
