const {Client}=require('pg'),assert=require('node:assert/strict'),migration=require('./migration.cjs');
require('node:test')('RC1 preflight, rollback, privilege drift, commit and old profile preservation',async t=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 const c=new Client();await c.connect();t.after(()=>c.end());
 const q=s=>c.query(s);
 assert.equal((await q('select current_database() db')).rows[0].db,'rc1_rehearsal');
 await q(`do $$begin if not exists(select from pg_roles where rolname='anon') then create role anon;create role authenticated;create role service_role bypassrls;end if;end$$;
 create schema auth;create function auth.uid() returns uuid language sql as $$select null::uuid$$;
 create table player_profiles(id uuid primary key default gen_random_uuid(),created_at timestamptz,user_id uuid unique,nickname text,level int,coins int,save_data jsonb);
 grant insert,update,delete on player_profiles to authenticated;
 insert into player_profiles(user_id,nickname,level,coins,save_data) values(gen_random_uuid(),'legacy',4,7,'{"unknown":[1,2],"credits":7}');
 create table afp_mode_matches(id uuid primary key default gen_random_uuid(),mode_id text not null,server_room_id text unique not null,status text,protocol_version int,build_id text not null,verified bool,result_json jsonb,created_at timestamptz,started_at timestamptz,finished_at timestamptz);
 create table afp_mode_match_players(match_id uuid,user_id uuid,seat smallint not null check(seat between 1 and 6),joined_at timestamptz,left_at timestamptz,unique(match_id,seat),primary key(match_id,user_id));`);
 await q(`create function public.afp__clean(text,integer) returns text language sql as
 $$ select left(btrim(regexp_replace(coalesce($1,''),'[[:space:]]+',' ','g')),greatest(1,$2)) $$`);
 const settings=async()=> (await q(`select proconfig from pg_proc where oid in
 ('public.afp__clean(text,integer)'::regprocedure,'public.afp_trophy_pair_ok(integer,integer)'::regprocedure)`)).rows;
 const before=(await q('select * from player_profiles')).rows;
 await q(migration('check'));
 assert.equal((await q("select proconfig from pg_proc where oid='public.afp__clean(text,integer)'::regprocedure")).rows[0].proconfig,null);
 assert.deepEqual((await q('select * from player_profiles')).rows,before);
 await assert.rejects(q(migration('apply').replace('DO $gate$','GRANT UPDATE(coins) ON player_profiles TO authenticated; DO $gate$')),/rc1_privilege/);
 await q('rollback');
 await q(migration('apply'));
 assert.deepEqual(await settings(),Array(2).fill({proconfig:['search_path=pg_catalog']}));
 assert.deepEqual((await q("select public.afp__clean('  a   b ',3) cleaned, public.afp_trophy_pair_ok(30,35) ok")).rows,[{cleaned:'a b',ok:true}]);
 assert.deepEqual((await q('select id,created_at,user_id,nickname,level,coins,save_data from player_profiles')).rows,before);
 await assert.rejects(q(migration('apply')),/already exists/);
 await q('rollback');
});
