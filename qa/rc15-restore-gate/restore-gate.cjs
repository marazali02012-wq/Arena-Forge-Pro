'use strict';
const fs=require('node:fs'),{createHash}=require('node:crypto');
const PIN='21fd9e7a5abb1d767228e296ebaffd95d6ba5f94';
function patch(src){
 const raw=Buffer.from(src);
 if(createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex')!==PIN)throw Error('upstream changed; re-audit');
 const edit=(a,b)=>{if(src.split(a).length!==2)throw Error('anchor mismatch');src=src.replace(a,()=>b)};
 edit("const bundle=JSON.parse(fs.readFileSync(B+'/data.json','utf8'));",`const bundle=JSON.parse(fs.readFileSync(B+'/data.json','utf8'));
const E=process.env;
if(E.AFP_DISPOSABLE_DB!=='yes'||!/^\\/[a-zA-Z0-9_./-]+\\/afp-pg\\.[a-zA-Z0-9]{8}$/.test(E.PGHOST||'')||E.PGPORT!=='55432'||E.PGUSER!=='postgres'||!/^([a-z][a-z0-9_]{0,62})$/.test(E.PGDATABASE||'')||['postgres','template0','template1'].includes(E.PGDATABASE)||E.PGSERVICE||E.PGHOSTADDR)throw Error('disposable socket-only rehearsal required');
const order=['afp_guilds','afp_players','afp_trophy_config','afp_player_trophies','afp_trophy_ledger','afp_friendships','afp_guild_members','afp_guild_raids','afp_guild_raid_attempts','afp_world_chat','online_matches','player_profiles'];
if(!bundle.tables||typeof bundle.tables!=='object'||order.some(t=>!Object.hasOwn(bundle.tables,t)))throw Error('missing expected backup table');
for(const [name,t] of Object.entries(bundle.tables)){
 const rows=JSON.parse(t.rows_json);
 if(!Array.isArray(rows)||!Number.isSafeInteger(t.count)||t.count<0||rows.length!==t.count||!/^([a-f0-9]{64})$/.test(t.fingerprint||''))throw Error('invalid backup table metadata');
 if(t.count&&!order.includes(name))throw Error('nonempty table outside restore order');
}`);
 edit("(async()=>{const c=new Client();await c.connect();const q=(s,a)=>c.query(s,a);",`(async()=>{const c=new Client({host:E.PGHOST,port:55432,user:'postgres',database:E.PGDATABASE});await c.connect();const q=(s,a)=>c.query(s,a);
 const target=(await q('select inet_server_addr() is null as local_socket,current_database() as db')).rows[0];
 if(target?.local_socket!==true||target.db!==E.PGDATABASE)throw Error('unexpected rehearsal target');
 await q("set time zone 'UTC'; set datestyle='ISO, YMD'; set intervalstyle='postgres'");`);
 edit(" const order=['afp_guilds','afp_players','afp_trophy_config','afp_player_trophies','afp_trophy_ledger','afp_friendships','afp_guild_members','afp_guild_raids','afp_guild_raid_attempts','afp_world_chat','online_matches','player_profiles'];\n",'');
 edit(" // migration on restored live data", " if(bad.length)throw Error('restore fingerprint mismatch');\n // migration on restored live data");
 edit("select id,user_id,level,coins,save_data from player_profiles order by id","select id,user_id,created_at,nickname,level,coins,save_data from player_profiles order by id");
 edit("select id,user_id,level,coins,save_data,save_revision,server_managed from player_profiles order by id","select id,user_id,created_at,nickname,level,coins,save_data,save_revision,server_managed from player_profiles order by id");
 edit(' await c.end();})()',` if(JSON.stringify(before)!==JSON.stringify(after.map(({save_revision,server_managed,...r})=>r))||after.some(r=>String(r.save_revision)!=='1'||r.server_managed!==false))throw Error('migration profile integrity mismatch');
 await c.end();})()`);
 return src;
}
module.exports={patch};
if(require.main===module)fs.writeFileSync(process.argv[3],patch(fs.readFileSync(process.argv[2],'utf8')),{flag:'wx',mode:0o600});
