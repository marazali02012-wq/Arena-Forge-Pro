'use strict';
const {test}=require('node:test'),assert=require('node:assert/strict'),{randomUUID}=require('node:crypto');
const {fork}=require('node:child_process'),{EventEmitter,once}=require('node:events');
const {postgresJournal}=require('./pg327.cjs');
const {Client}=require('pg');
async function connect(){
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 assert.match(process.env.PGHOST,/^\/tmp\/afp-pg\./);
 const db=new Client();await db.connect();return db;
}
async function run(){
 const db=await connect();
 const admin={
   from:()=>({select:()=>({in:()=>({data:[]})})}),
   async rpc(name,args){
     assert.equal(name,'afp_journal_four');
     return {data:(await db.query('select afp_journal_four($1,$2,$3,$4,$5) a',Object.values(args))).rows[0].a};
   }
 };
 const log=await postgresJournal(admin);
 const create=require('./host.cjs').factory({...process.env,AFP_LOCAL_QA:'1',AFP_FOUR_MAX:1},admin,log);
 const queue=require('./queue.cjs').createQueue(create);
 const saved=create.saved[0],users=JSON.parse(process.argv[3]);
 const seen=new Set();
 class Peer extends EventEmitter{
   readyState=1;
   close(){process.exit(3)}
   send(raw){
     const m=JSON.parse(raw);
     if(m.type==='lobby'&&!this.ready){
       this.ready=true;this.emit('message',JSON.stringify({type:'ready',matchId:m.matchId}));
     }
     if(m.type!=='battle_state')return;
     if(m.seat!==this.n+1||saved&&m.matchId!==saved.id)process.exit(4);
     if(!saved&&m.seat===1&&!m.lastSeq&&this.sent!==m.state.snapshot.elapsed){
       this.sent=m.state.snapshot.elapsed;
       for(const cardId of m.state.own.hand)this.emit('message',JSON.stringify({type:'play',matchId:m.matchId,seq:1,cardId,lane:1,x:.35}));
     }
     if(m.roster.players.every(p=>p.connected)&&m.state.snapshot.elapsed>(saved?2:1)&&(this.n||m.lastSeq===1))seen.add(this.n);
     if(seen.size===4)process.exit(0);
   }
 }
 for(const i of saved?[2,3,1,0]:[0,1,2,3]){
   const peer=new Peer();peer.n=i;
   queue.route(users[i],peer,{modeId:'colossus',partySize:4,matchId:saved?.id});
 }
 setTimeout(()=>process.exit(2),65000);
}
if(process.argv[2]==='worker')run().catch(err=>{console.error(err);process.exit(1)});
else test('PG restart with pinned Chromium, reverse rejoin and acknowledged command',{skip:!process.env.AFP_FOUR_HTML},async t=>{
 const db=await connect();t.after(()=>db.end());
 await db.query(`create role anon;create role authenticated;create role service_role;
 create table afp_mode_matches(id uuid primary key default gen_random_uuid(),mode_id text,server_room_id text unique,status text,protocol_version int,build_id text,verified boolean,result_json jsonb,finished_at timestamptz);
 create table afp_mode_match_players(match_id uuid references afp_mode_matches(id),user_id uuid,seat smallint,primary key(match_id,user_id),unique(match_id,seat));`);
 for(const file of ['result','pg327'])await db.query(require('node:fs').readFileSync(__dirname+'/'+file+'.sql','utf8'));
 const users=Array.from({length:4},()=>randomUUID());
 let previous=0;
 for(let n=0;n<2;n++){
   const child=fork(__filename,['worker',JSON.stringify(users)]);
   const [code]=await once(child,'exit');assert.equal(code,0);
   const {rows:[r]}=await db.query('select seq,pg_column_size(commands) bytes from afp_running_four');
   assert(r.seq>previous);previous=r.seq;
   console.log({restart:n,...r});
 }
});
