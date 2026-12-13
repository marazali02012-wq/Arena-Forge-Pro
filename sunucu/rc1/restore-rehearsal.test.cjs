'use strict';
// ChatGPT 3fe1c083 fixture (qa/rc15-restore-gate) run against the integrated sunucu/rc1/restore-rehearsal.cjs (Claude 13.12.2026).
// No database: a fake pg client and fs. The live restore rehearsal itself needs the private backup (see RC15-YEDEK.md).
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const candidate=fs.readFileSync(__dirname+'/restore-rehearsal.cjs','utf8');
const order=['afp_guilds','afp_players','afp_trophy_config','afp_player_trophies','afp_trophy_ledger','afp_friendships','afp_guild_members','afp_guild_raids','afp_guild_raid_attempts','afp_world_chat','online_matches','player_profiles'];
const fp='a'.repeat(64),row={id:'id',user_id:'uid',created_at:'date',nickname:'QA',level:1,coins:5,save_data:{}};
async function fixture(source,opts={}){
 const calls=[],tables=Object.fromEntries(order.map(t=>[t,{count:0,rows_json:'[]',fingerprint:fp}]));
 if(opts.extra)tables.extra={count:1,rows_json:'[{}]',fingerprint:fp};
 if(opts.badCount)tables.player_profiles.count=1;
 const env={AFP_DISPOSABLE_DB:'yes',PGHOST:'/tmp/afp-pg.Abc12345',PGPORT:'55432',PGUSER:'postgres',PGDATABASE:'afp_qa',...(opts.env||{})};
 let exit=0,connected=false;
 class Client{constructor(o){this.o=o}async connect(){connected=true}async query(s){calls.push(s);if(s.startsWith('select inet_server_addr'))return {rows:[{local_socket:!opts.remote,db:'afp_qa'}]};if(s.startsWith('select encode'))return {rows:[{f:opts.badHash?'b'.repeat(64):fp}]};if(s.startsWith('select id,user_id')){if(s.includes('save_revision'))return {rows:[{...row,...(opts.changed?{coins:99}:{}),save_revision:opts.badRev?'2':'1',server_managed:false}]};return {rows:[row]}}return {rows:[]}}async end(){}}
 const fakeFs={readFileSync:p=>opts.fs&&p===env.AFP_AUTH_BACKUP?opts.fs.readFileSync(p,'utf8'):p.endsWith('data.json')?JSON.stringify({tables}):p.endsWith('schema-subset.sql')?'SCHEMA':'APPLY'};
 try{vm.runInNewContext(source,{require:k=>k==='pg'?{Client}:fakeFs,process:{argv:['node','script','backup','apply'],env,exit:c=>{exit=c}},console:{log(){},error(){}}})}catch{exit=1}
 for(let i=0;i<80;i++)await new Promise(setImmediate);
 return {exit,connected,applied:calls.includes('APPLY'),writes:calls.some(s=>s.startsWith('create schema'))};
}
test('candidate rejects hash mismatch before apply',async()=>{const r=await fixture(candidate,{badHash:true});assert.equal(r.exit,1);assert.equal(r.applied,false)});
test('clean rehearsal succeeds',async()=>{const r=await fixture(candidate);assert.equal(r.exit,0);assert.equal(r.applied,true)});
test('changed profile fails migration verification',async()=>{assert.equal((await fixture(candidate,{changed:true})).exit,1)});
test('bad revision fails migration verification',async()=>{assert.equal((await fixture(candidate,{badRev:true})).exit,1)});
test('remote host rejected before connection',async()=>{const r=await fixture(candidate,{env:{PGHOST:'db.example.invalid'}});assert.equal(r.exit,1);assert.equal(r.connected,false)});
test('unexpected server address rejected before writes',async()=>{const r=await fixture(candidate,{remote:true});assert.equal(r.exit,1);assert.equal(r.writes,false)});
test('unexpected populated table fails before connection',async()=>{const r=await fixture(candidate,{extra:true});assert.equal(r.exit,1);assert.equal(r.connected,false)});
test('wrong row count fails before connection',async()=>{const r=await fixture(candidate,{badCount:true});assert.equal(r.exit,1);assert.equal(r.connected,false)});
test('auth backup with an unknown generated column is refused before connection',async()=>{const p=require('node:path').join(require('node:os').tmpdir(),'afp-auth-gen-'+process.pid+'.json');fs.writeFileSync(p,JSON.stringify({tables:{users:{count:0,rows_json:'[]',fingerprint:fp,primary_key:'id',columns:[{name:'id',type:'uuid',notnull:true,generated:false},{name:'x',type:'text',notnull:false,generated:true}]},identities:{count:0,rows_json:'[]',fingerprint:fp,primary_key:'id',columns:[{name:'id',type:'uuid',notnull:true,generated:false}]},schema_migrations:{count:0,rows_json:'[]',fingerprint:fp,primary_key:'version',columns:[{name:'version',type:'character varying(255)',notnull:true,generated:false}]}}}));
 const real=require('node:fs');try{const r=await fixture(candidate,{env:{AFP_AUTH_BACKUP:p},fs:real});assert.equal(r.exit,1);assert.equal(r.connected,false)}finally{real.unlinkSync(p)}});
