'use strict';
// Claude 13.12.2026 · final migration with the PostgreSQL match journals (1v1 duel/journal.sql, 2v2 kolosus/pg327.sql):
// apply → ChatGPT journal-readiness.sql (b6ef5108) → running match blocks cutover and rollback → ChatGPT guarded rollback
// (rc15-rollback-guard.cjs, rollback.sql unchanged) after rollback-journals.sql → nothing of RC1 left → apply again.
// Needs a disposable PostgreSQL database named rc1_rehearsal (fresh-pg.sh with AFP_PG_DBNAME=rc1_rehearsal).
const {Client}=require('pg'),assert=require('node:assert/strict'),fs=require('node:fs'),{randomUUID}=require('node:crypto');
const migration=require('./migration.cjs'),guard=require('./rc15-rollback-guard.cjs');
const PIN='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b';
const READY=fs.readFileSync(__dirname+'/journal-readiness.sql','utf8'),DOWN=fs.readFileSync(__dirname+'/rollback-journals.sql','utf8');
const ROLLBACK_FILE=__dirname+'/rollback.sql';
require('node:test')('journals in the final migration: readiness, running-match refusal, guarded rollback, re-apply',async t=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 const c=new Client();await c.connect();t.after(()=>c.end());
 const q=(s,a)=>c.query(s,a);
 assert.equal((await q('select current_database() db')).rows[0].db,'rc1_rehearsal');
 await q(`do $$begin if not exists(select from pg_roles where rolname='anon') then create role anon;create role authenticated;create role service_role bypassrls;end if;end$$;
 create schema auth;create function auth.uid() returns uuid language sql as $$select null::uuid$$;
 create table player_profiles(id uuid primary key default gen_random_uuid(),created_at timestamptz,user_id uuid unique,nickname text,level int,coins int,save_data jsonb);
 grant insert,update,delete on player_profiles to authenticated;
 insert into player_profiles(user_id,nickname,level,coins,save_data) values(gen_random_uuid(),'legacy',4,7,'{"credits":7}');
 create table afp_mode_matches(id uuid primary key default gen_random_uuid(),mode_id text not null,server_room_id text unique not null,status text,protocol_version int,build_id text not null,verified bool,result_json jsonb,created_at timestamptz,started_at timestamptz,finished_at timestamptz);
 create table afp_mode_match_players(match_id uuid,user_id uuid,seat smallint not null check(seat between 1 and 6),joined_at timestamptz,left_at timestamptz,unique(match_id,seat),primary key(match_id,user_id));
 create function public.afp__clean(text,integer) returns text language sql as $$ select left(btrim(regexp_replace(coalesce($1,''),'[[:space:]]+',' ','g')),greatest(1,$2)) $$;`);
 const profiles=async()=>(await q('select id,created_at,user_id,nickname,level,coins,save_data from player_profiles order by id')).rows;
 const rc1Objects=async()=>(await q(`select string_agg(n,',' order by n) s from (
   select proname n from pg_proc where pronamespace='public'::regnamespace and proname in ('afp_journal_duel','afp_journal_four','afp_native_finish','afp_four_result','afp_save_profile','afp_claim_grant','afp_settle_mode')
   union all select relname from pg_class where relnamespace='public'::regnamespace and relname in ('afp_running_duel','afp_running_four','afp_reward_grants','afp_mode_receipts','afp_enrollment_backup')) x`)).rows[0].s;
 const before=await profiles();
 await q(migration('apply'));
 assert.equal(await rc1Objects(),'afp_claim_grant,afp_enrollment_backup,afp_four_result,afp_journal_duel,afp_journal_four,afp_mode_receipts,afp_native_finish,afp_reward_grants,afp_running_duel,afp_running_four,afp_save_profile,afp_settle_mode');
 // ChatGPT c091e82f grant: the duel host (service_role) reads its trophy receipt columns; players cannot read the ledger.
 await q("set role service_role; select match_id,user_id,delta,trophies_after from public.afp_trophy_ledger limit 0; reset role");
 await assert.rejects(q("set role service_role; select note from public.afp_trophy_ledger limit 0").finally(()=>q('reset role')),/permission denied/);
 for(const role of ['anon','authenticated'])
  await assert.rejects(q(`set role ${role}; select delta from public.afp_trophy_ledger limit 0`).finally(()=>q('reset role')),/permission denied/);
 await q(READY); // ChatGPT gate: both journals present, RLS, SECURITY DEFINER + search_path, ACL, empty
 // Journals are service-only.
 for(const role of ['anon','authenticated'])
  await assert.rejects(q(`set role ${role}; select public.afp_journal_duel('load',null,null,null,null)`).finally(()=>q('reset role')),/permission denied/);
 // A running 1v1 and a running 2v2 block the cutover gate and the rollback; nothing is dropped.
 const duel=randomUUID(),four=randomUUID(),users=[randomUUID(),randomUUID(),randomUUID(),randomUUID()];
 await q(`select public.afp_journal_duel('open',$1,0,$2,$3)`,[duel,JSON.stringify({mode:'arena',users:users.slice(0,2),stage:[1,1]}),PIN+':vm-sim:rng2']);
 await assert.rejects(q(READY),/journal_cutover_refused_active_rooms: duel/);await q('rollback');
 await assert.rejects(q(DOWN),/rc1_rollback_refused_running_match: afp_running_duel 1/);await q('rollback');
 await q(`select public.afp_journal_duel('abort',$1,null,null,null)`,[duel]);
 await q(`select public.afp_journal_four('open',$1,0,$2,$3)`,[four,JSON.stringify({users}),PIN]);
 await assert.rejects(q(DOWN),/rc1_rollback_refused_running_match: afp_running_four 1/);await q('rollback');
 assert.equal(await rc1Objects(),'afp_claim_grant,afp_enrollment_backup,afp_four_result,afp_journal_duel,afp_journal_four,afp_mode_receipts,afp_native_finish,afp_reward_grants,afp_running_duel,afp_running_four,afp_save_profile,afp_settle_mode');
 // 2v2 journal has no abort operation: an operator clears an unsettled room only after the match is cancelled elsewhere.
 await q('delete from public.afp_running_four where room=$1',[four]);
 // Player writes exist → rollback-journals refuses as rollback.sql would (both or neither).
 await q('alter table player_profiles disable trigger afp_save_revision; update player_profiles set save_revision=2; alter table player_profiles enable trigger afp_save_revision');
 await assert.rejects(q(DOWN),/rc1_rollback_refused_writes_exist/);await q('rollback');
 await q('alter table player_profiles disable trigger afp_save_revision; update player_profiles set save_revision=1; alter table player_profiles enable trigger afp_save_revision');
 // Clean: journals down, then ChatGPT's guarded rollback of the exact pinned rollback.sql.
 await q(DOWN);
 const fp=(await q(guard.main(['fingerprint']).replace(/^BEGIN[^;]*;/,'BEGIN;').replace(/COMMIT;\s*$/,''))).find?.(r=>r.rows?.[0]?.rollback_fingerprint)?.rows[0].rollback_fingerprint;
 await q('commit');
 assert.match(fp,/^[a-f0-9]{64}$/);
 await q(guard.main(['guard',fp,ROLLBACK_FILE]));
 assert.equal(await rc1Objects(),null);
 assert.deepEqual(await profiles(),before);
 // Forward again after a rollback.
 await q(migration('apply'));await q(READY);
 assert.deepEqual(await profiles(),before);
});
