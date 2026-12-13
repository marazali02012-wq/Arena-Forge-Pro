'use strict';
// Claude 13.12.2026 · one result and one payout per player per match on the final RC1.5 schema (migration.cjs apply,
// journals included), with real concurrency (separate PostgreSQL connections). Complements trophy.test (afp_trophy_settle,
// 20 parallel), qa/rewards.test (afp_claim_grant, 10 parallel) and kolosus/result.test (afp_four_result retries).
// Needs a disposable PostgreSQL database (fresh-pg.sh, AFP_PG_DBNAME=rc1_rehearsal).
const {Pool}=require('pg'),assert=require('node:assert/strict'),{randomUUID}=require('node:crypto');
const migration=require('../rc1/migration.cjs');
const PIN='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b';
require('node:test')('one payout per player per match under concurrent and replayed settlement',async t=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 const db=new Pool({max:12});t.after(()=>db.end());
 const q=(s,a)=>db.query(s,a);
 await q(`do $$begin if not exists(select from pg_roles where rolname='anon') then create role anon;create role authenticated;create role service_role bypassrls;end if;end$$;
 create schema auth;create function auth.uid() returns uuid language sql as $$select null::uuid$$;
 create table player_profiles(id uuid primary key default gen_random_uuid(),created_at timestamptz,user_id uuid unique,nickname text,level int,coins int,save_data jsonb);
 create table afp_mode_matches(id uuid primary key default gen_random_uuid(),mode_id text not null,server_room_id text unique not null,status text,protocol_version int,build_id text not null,verified bool,result_json jsonb,created_at timestamptz,started_at timestamptz,finished_at timestamptz);
 create table afp_mode_match_players(match_id uuid,user_id uuid,seat smallint not null check(seat between 1 and 6),joined_at timestamptz,left_at timestamptz,unique(match_id,seat),primary key(match_id,user_id));
 create function public.afp__clean(text,integer) returns text language sql as $$ select left(btrim(regexp_replace(coalesce($1,''),'[[:space:]]+',' ','g')),greatest(1,$2)) $$;`);
 await q(migration('apply'));
 const users=Array.from({length:6},()=>randomUUID());
 for(const u of users)await q(`insert into player_profiles(user_id,nickname,level,coins,save_data,server_managed) values($1,'p',1,0,'{"credits":0}',true)`,[u]);
 const arena=async u=>(await q(`select save_data->'afpModeRewards'->'arena' r from player_profiles where user_id=$1`,[u])).rows[0].r;
 const receipts=async room=>+(await q('select count(*) n from afp_mode_receipts where room=$1',[room])).rows[0].n;
 const finish=(room,a,b,w=1)=>q('select afp_native_finish($1,$2,$3,$4,$5,$6) n',[room,'arena',[a,b],w,[0,0],[0,0]]).then(r=>r.rows[0].n);

 // 1. Twelve concurrent finishes of one 1v1 room: two receipts, each player paid once.
 const r1=randomUUID();
 const n1=await Promise.all(Array.from({length:12},()=>finish(r1,users[0],users[1])));
 assert.equal(n1.reduce((a,b)=>a+b,0),2);
 assert.equal(await receipts(r1),2);
 assert.deepEqual([(await arena(users[0])).wins,(await arena(users[0])).tokens,(await arena(users[1])).losses,(await arena(users[1])).tokens],[1,2,1,0]);
 // Same room, different winner or roster: refused, nothing changes.
 await assert.rejects(finish(r1,users[0],users[1],2),/conflicting_native_result/);
 await assert.rejects(finish(r1,users[1],users[0],1),/conflicting_native_result/);
 assert.equal((await arena(users[0])).tokens,2);

 // 2. Journal finish (restart replay) racing direct finishes of the same room: still one payout.
 const r2=randomUUID(),digest='a'.repeat(64);
 await q(`select afp_journal_duel('open',$1,0,$2,$3)`,[r2,JSON.stringify({mode:'arena',users:[users[2],users[3]],stage:[0,0]}),PIN+':vm-sim:rng2']);
 await q(`select afp_journal_duel('step',$1,0,null,$2)`,[r2,digest]);
 const jf=()=>q(`select afp_journal_duel('finish',$1,1,$2,$3) n`,[r2,JSON.stringify({winner:2,captures:[0,0]}),digest]).then(r=>+r.rows[0].n,e=>String(e.message));
 const mixed=await Promise.all([jf(),jf(),finish(r2,users[2],users[3],2),finish(r2,users[2],users[3],2),jf()]);
 assert.equal(await receipts(r2),2);
 assert.equal(mixed.filter(x=>typeof x==='number').reduce((a,b)=>a+b,0),2,JSON.stringify(mixed));
 assert.ok(mixed.filter(x=>typeof x==='string').every(m=>/no rows|stale_journal/.test(m)),JSON.stringify(mixed));
 assert.equal((await arena(users[3])).tokens,2);
 assert.equal(+(await q('select count(*) n from afp_running_duel')).rows[0].n,0);

 // 3. 2v2: twelve concurrent results, exactly one accepted; a different winner afterwards is refused.
 const r3=randomUUID(),four=users.slice(2,6);
 const f=await Promise.all(Array.from({length:12},()=>q('select afp_four_result($1,$2,$3) r',[r3,four,'A']).then(r=>r.rows[0].r)));
 assert.equal(f.filter(Boolean).length,1);
 await assert.rejects(q('select afp_four_result($1,$2,$3)',[r3,four,'B']),/conflicting_four_result/);
 assert.equal(+(await q('select count(*) n from afp_mode_match_players p join afp_mode_matches m on m.id=p.match_id where m.server_room_id=$1',[r3])).rows[0].n,4);

 // 4. One reward grant per player per room (afp_one_room_payment).
 await q(`insert into afp_reward_grants(user_id,source,source_key,items,room_id) values($1,'mode','a','[{"kind":"credits","amount":5}]',$2)`,[users[0],r1]);
 await assert.rejects(q(`insert into afp_reward_grants(user_id,source,source_key,items,room_id) values($1,'mode','b','[{"kind":"credits","amount":5}]',$2)`,[users[0],r1]),/afp_one_room_payment/);

 // 5. Another room is another match: paid once more, never twice for the same room.
 const r4=randomUUID();
 assert.equal(await finish(r4,users[0],users[1]),2);
 assert.equal((await arena(users[0])).tokens,4);
 assert.equal(+(await q('select count(*) n from afp_mode_receipts where account=$1',[users[0]])).rows[0].n,2);
});
