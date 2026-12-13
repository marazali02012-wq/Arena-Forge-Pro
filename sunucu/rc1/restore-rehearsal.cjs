// Claude 13.12.2026 · restore rehearsal for the private public-schema backup bundle (rows_json + fingerprints).
// usage: yayin/rc1/fresh-pg.sh node sunucu/rc1/restore-rehearsal.cjs BACKUP_DIR apply.sql   (BACKUP_DIR has data.json + schema-subset.sql)
const {Client}=require('pg'),fs=require('fs');const B=process.argv[2],APPLY=process.argv[3];
const bundle=JSON.parse(fs.readFileSync(B+'/data.json','utf8'));
const FP=t=>`select encode(sha256(convert_to(coalesce(string_agg(encode(sha256(convert_to(to_jsonb(x)::text,'UTF8')),'hex'),'' order by encode(sha256(convert_to(to_jsonb(x)::text,'UTF8')),'hex')),''),'UTF8')),'hex') f from public.${t} x`;
(async()=>{const c=new Client();await c.connect();const q=(s,a)=>c.query(s,a);
 await q(`create schema auth; create table auth.users(id uuid primary key);
  create or replace function auth.uid() returns uuid language sql stable as $$select null::uuid$$;
  do $$begin create role anon nologin; create role authenticated nologin; create role service_role nologin bypassrls; exception when duplicate_object then null; end$$;`);
 const ids=new Set();for(const t of Object.values(bundle.tables))for(const r of JSON.parse(t.rows_json))for(const [k,v] of Object.entries(r))
  if(/user|requester|host_id|guest_id|opponent|sender|recipient|reporter|blocker|blocked|invite/.test(k)&&typeof v==='string'&&/^[0-9a-f-]{36}$/.test(v))ids.add(v);
 for(const id of ids)await q('insert into auth.users values($1)',[id]);
 await q(fs.readFileSync(B+'/schema-subset.sql','utf8'));
 const order=['afp_guilds','afp_players','afp_trophy_config','afp_player_trophies','afp_trophy_ledger','afp_friendships','afp_guild_members','afp_guild_raids','afp_guild_raid_attempts','afp_world_chat','online_matches','player_profiles'];
 for(const t of order){const rows=bundle.tables[t].rows_json;if(!bundle.tables[t].count)continue;
  const ident=(await q(`select bool_or(attidentity='a') a from pg_attribute where attrelid='public.${t}'::regclass`)).rows[0].a;
  await q(`insert into public.${t} ${ident?'overriding system value ':''}select * from jsonb_populate_recordset(null::public.${t},$1::jsonb)`,[rows]);}
 await q(`select setval(pg_get_serial_sequence('public.afp_trophy_ledger','id'),(select max(id) from public.afp_trophy_ledger))`);
 let ok=0,bad=[];for(const t of order){const f=(await q(FP(t))).rows[0].f;f===bundle.tables[t].fingerprint?ok++:bad.push(t)}
 console.log('auth ids stubbed',ids.size,'| tables restored with identical fingerprint',ok+'/'+order.length,bad.length?'MISMATCH '+bad:'');
 // migration on restored live data (only player_profiles + trophy/mode objects matter for the gate)
 await q(`create table if not exists public.afp_mode_matches(id uuid primary key default gen_random_uuid(),mode_id text not null,server_room_id text unique not null,status text not null default 'matched',protocol_version int not null default 1,build_id text not null,verified boolean not null default false,result_json jsonb,created_at timestamptz not null default now(),started_at timestamptz,finished_at timestamptz);
  create table if not exists public.afp_mode_match_players(match_id uuid references afp_mode_matches(id) on delete cascade,user_id uuid,seat smallint not null check(seat between 1 and 6),joined_at timestamptz not null default now(),left_at timestamptz,unique(match_id,seat),primary key(match_id,user_id));
  create table if not exists public.afp_mode_progress(user_id uuid,mode_id text,payload jsonb not null default '{}',revision bigint not null default 1,updated_at timestamptz not null default now(),primary key(user_id,mode_id));
  grant select,insert,update,delete on public.player_profiles to authenticated; grant select,insert on public.player_profiles to anon; grant all on all tables in schema public to service_role;`);
 const before=(await q('select id,user_id,level,coins,save_data from player_profiles order by id')).rows;
 await q(fs.readFileSync(APPLY,'utf8'));
 const after=(await q('select id,user_id,level,coins,save_data,save_revision,server_managed from player_profiles order by id')).rows;
 console.log('apply on restored live rows: ok | profiles',before.length,'->',after.length,'| data unchanged',JSON.stringify(before)===JSON.stringify(after.map(({save_revision,server_managed,...r})=>r)),'| revision',after.map(r=>r.save_revision).join(','));
 await c.end();})().catch(e=>{console.error('FAIL',e.message);process.exit(1)});
