// Claude 13.12.2026 · restore rehearsal for the private public-schema backup bundle (rows_json + fingerprints).
// usage: [AFP_AUTH_BACKUP=auth.json] yayin/rc1/fresh-pg.sh node sunucu/rc1/restore-rehearsal.cjs BACKUP_DIR apply.sql   (BACKUP_DIR has data.json + schema-subset.sql)
// ChatGPT b9e573a4 line / 59adf3a3 restore gate applied (disposable socket-only target, metadata checks, fail on any mismatch).
// AFP_AUTH_BACKUP (rc15-auth-export.sql output): auth.users, auth.identities, auth.schema_migrations are restored with their
// exact column types first, generated columns recomputed by Supabase's own expressions, then every account id the public
// rows reference must exist. Without it, referenced ids are stubbed as before.
const {Client}=require('pg'),fs=require('fs');const B=process.argv[2],APPLY=process.argv[3];
const bundle=JSON.parse(fs.readFileSync(B+'/data.json','utf8'));
const E=process.env;
if(E.AFP_DISPOSABLE_DB!=='yes'||!/^\/[a-zA-Z0-9_./-]+\/afp-pg\.[a-zA-Z0-9]{8}$/.test(E.PGHOST||'')||E.PGPORT!=='55432'||E.PGUSER!=='postgres'||!/^([a-z][a-z0-9_]{0,62})$/.test(E.PGDATABASE||'')||['postgres','template0','template1'].includes(E.PGDATABASE)||E.PGSERVICE||E.PGHOSTADDR)throw Error('disposable socket-only rehearsal required');
const order=['afp_guilds','afp_players','afp_trophy_config','afp_player_trophies','afp_trophy_ledger','afp_friendships','afp_guild_members','afp_guild_raids','afp_guild_raid_attempts','afp_world_chat','online_matches','player_profiles'];
if(!bundle.tables||typeof bundle.tables!=='object'||order.some(t=>!Object.hasOwn(bundle.tables,t)))throw Error('missing expected backup table');
for(const [name,t] of Object.entries(bundle.tables)){
 const rows=JSON.parse(t.rows_json);
 if(!Array.isArray(rows)||!Number.isSafeInteger(t.count)||t.count<0||rows.length!==t.count||!/^([a-f0-9]{64})$/.test(t.fingerprint||''))throw Error('invalid backup table metadata');
 if(t.count&&!order.includes(name))throw Error('nonempty table outside restore order');
}
const AUTH=E.AFP_AUTH_BACKUP?JSON.parse(fs.readFileSync(E.AFP_AUTH_BACKUP,'utf8')):null;
const AUTH_ORDER=['users','identities','schema_migrations'];
// Supabase Auth generated columns (auth.users.confirmed_at, auth.identities.email); anything else generated is unknown: refuse.
const GEN={'users.confirmed_at':'least(email_confirmed_at,phone_confirmed_at)','identities.email':"lower(identity_data->>'email')"};
if(AUTH){
 if(!AUTH.tables||AUTH_ORDER.some(t=>!Object.hasOwn(AUTH.tables,t))||Object.keys(AUTH.tables).length!==AUTH_ORDER.length)throw Error('invalid auth backup tables');
 for(const t of AUTH_ORDER){const a=AUTH.tables[t],rows=JSON.parse(a.rows_json);
  if(!Array.isArray(rows)||rows.length!==a.count||!/^([a-f0-9]{64})$/.test(a.fingerprint||'')||!Array.isArray(a.columns)||!a.columns.length||!/^[a-z_]+(,[a-z_]+)*$/.test(a.primary_key||''))throw Error('invalid auth backup metadata');
  for(const col of a.columns){if(!/^[a-z_]+$/.test(col.name)||!/^[a-z ]+(\(\d+\))?$/.test(col.type))throw Error('invalid auth column');if(col.generated&&!GEN[t+'.'+col.name])throw Error('unknown generated auth column '+t+'.'+col.name)}}
}
const FP=(t,schema='public')=>`select encode(sha256(convert_to(coalesce(string_agg(encode(sha256(convert_to(to_jsonb(x)::text,'UTF8')),'hex'),'' order by encode(sha256(convert_to(to_jsonb(x)::text,'UTF8')),'hex')),''),'UTF8')),'hex') f from ${schema}.${t} x`;
(async()=>{const c=new Client({host:E.PGHOST,port:55432,user:'postgres',database:E.PGDATABASE});await c.connect();const q=(s,a)=>c.query(s,a);
 const target=(await q('select inet_server_addr() is null as local_socket,current_database() as db')).rows[0];
 if(target?.local_socket!==true||target.db!==E.PGDATABASE)throw Error('unexpected rehearsal target');
 await q("set time zone 'UTC'; set datestyle='ISO, YMD'; set intervalstyle='postgres'");
 await q(`create schema auth;${AUTH?'':' create table auth.users(id uuid primary key);'}
  create or replace function auth.uid() returns uuid language sql stable as $$select null::uuid$$;
  do $$begin create role anon nologin; create role authenticated nologin; create role service_role nologin bypassrls; exception when duplicate_object then null; end$$;`);
 const ids=new Set();for(const t of Object.values(bundle.tables))for(const r of JSON.parse(t.rows_json))for(const [k,v] of Object.entries(r))
  if(/user|requester|host_id|guest_id|opponent|sender|recipient|reporter|blocker|blocked|invite/.test(k)&&typeof v==='string'&&/^[0-9a-f-]{36}$/.test(v))ids.add(v);
 let authOk=0;
 if(!AUTH)for(const id of ids)await q('insert into auth.users values($1)',[id]);
 else{
  for(const t of AUTH_ORDER){const a=AUTH.tables[t];
   const cols=a.columns.map(c=>`${c.name} ${c.type}${c.generated?` generated always as (${GEN[t+'.'+c.name]}) stored`:''}${c.notnull?' not null':''}`);
   await q(`create table auth.${t}(${cols.join(',')},primary key(${a.primary_key})${t==='identities'?',foreign key(user_id) references auth.users(id)':''})`);
   const plain=a.columns.filter(c=>!c.generated).map(c=>c.name).join(',');
   if(a.count)await q(`insert into auth.${t}(${plain}) select ${plain} from jsonb_populate_recordset(null::auth.${t},$1::jsonb)`,[a.rows_json]);
   const f=(await q(FP(t,'auth'))).rows[0].f;if(f!==a.fingerprint)throw Error('auth restore fingerprint mismatch '+t);authOk++;}
  const missing=(await q('select x from unnest($1::uuid[]) x where not exists(select 1 from auth.users u where u.id=x)',[[...ids]])).rows.length;
  console.log('auth tables restored with identical fingerprint',authOk+'/'+AUTH_ORDER.length,'| accounts',AUTH.tables.users.count,'| public account refs',ids.size,'missing',missing);
  if(missing)throw Error('public rows reference accounts missing from the auth backup');
 }
 await q(fs.readFileSync(B+'/schema-subset.sql','utf8'));
 for(const t of order){const rows=bundle.tables[t].rows_json;if(!bundle.tables[t].count)continue;
  const ident=(await q(`select bool_or(attidentity='a') a from pg_attribute where attrelid='public.${t}'::regclass`)).rows[0].a;
  await q(`insert into public.${t} ${ident?'overriding system value ':''}select * from jsonb_populate_recordset(null::public.${t},$1::jsonb)`,[rows]);}
 await q(`select setval(pg_get_serial_sequence('public.afp_trophy_ledger','id'),(select max(id) from public.afp_trophy_ledger))`);
 let ok=0,bad=[];for(const t of order){const f=(await q(FP(t))).rows[0].f;f===bundle.tables[t].fingerprint?ok++:bad.push(t)}
 console.log(AUTH?'auth restored':'auth ids stubbed',AUTH?authOk:ids.size,'| tables restored with identical fingerprint',ok+'/'+order.length,bad.length?'MISMATCH '+bad:'');
 if(bad.length)throw Error('restore fingerprint mismatch');
 // migration on restored live data (only player_profiles + trophy/mode objects matter for the gate)
 await q(`create table if not exists public.afp_mode_matches(id uuid primary key default gen_random_uuid(),mode_id text not null,server_room_id text unique not null,status text not null default 'matched',protocol_version int not null default 1,build_id text not null,verified boolean not null default false,result_json jsonb,created_at timestamptz not null default now(),started_at timestamptz,finished_at timestamptz);
  create table if not exists public.afp_mode_match_players(match_id uuid references afp_mode_matches(id) on delete cascade,user_id uuid,seat smallint not null check(seat between 1 and 6),joined_at timestamptz not null default now(),left_at timestamptz,unique(match_id,seat),primary key(match_id,user_id));
  create table if not exists public.afp_mode_progress(user_id uuid,mode_id text,payload jsonb not null default '{}',revision bigint not null default 1,updated_at timestamptz not null default now(),primary key(user_id,mode_id));
  grant select,insert,update,delete on public.player_profiles to authenticated; grant select,insert on public.player_profiles to anon; grant all on all tables in schema public to service_role;`);
 const before=(await q('select id,user_id,created_at,nickname,level,coins,save_data from player_profiles order by id')).rows;
 await q(fs.readFileSync(APPLY,'utf8'));
 const after=(await q('select id,user_id,created_at,nickname,level,coins,save_data,save_revision,server_managed from player_profiles order by id')).rows;
 console.log('apply on restored live rows: ok | profiles',before.length,'->',after.length,'| data unchanged',JSON.stringify(before)===JSON.stringify(after.map(({save_revision,server_managed,...r})=>r)),'| revision',after.map(r=>r.save_revision).join(','));
 if(JSON.stringify(before)!==JSON.stringify(after.map(({save_revision,server_managed,...r})=>r))||after.some(r=>String(r.save_revision)!=='1'||r.server_managed!==false))throw Error('migration profile integrity mismatch');
 await c.end();})().catch(e=>{console.error('FAIL',e.message);process.exit(1)});
