'use strict';
const {test}=require('node:test'),assert=require('node:assert/strict');
const {EventEmitter}=require('node:events'),fs=require('node:fs'),os=require('node:os');
const {fork}=require('node:child_process');
const {DatabaseSync}=require('node:sqlite');
const config={modeId:'colossus',partySize:4};
if(process.argv[2]==='worker'){
 const db={from:()=>({select:()=>({in:()=>({data:[]})})})};
 const create=require('./host.cjs').factory({...process.env,AFP_LOCAL_QA:'1',AFP_FOUR_MAX:2},db);
 const queue=require('./queue.cjs').createQueue(create);
 const done=new Set(),ids=[];
 class Peer extends EventEmitter{
   readyState=1;
   close(){this.readyState=3}
   send(raw){
     const m=JSON.parse(raw);
     if(m.type==='match_found'){this.id=m.matchId;ids[this.n]=m.matchId}
     if(m.type==='lobby'&&!m.roster.players[m.seat-1].ready&&!this.ready){
       this.ready=true;this.emit('message',JSON.stringify({type:'ready',matchId:this.id}));
     }
     if(m.type!=='battle_state')return;
     assert.equal(m.seat,this.n%4+1);
     if(!create.saved.length&&m.seat===1&&!m.lastSeq&&this.sent!==m.state.snapshot.elapsed){
       this.sent=m.state.snapshot.elapsed;
       for(const cardId of m.state.own.hand)this.emit('message',JSON.stringify({type:'play',matchId:this.id,seq:1,cardId,lane:1,x:.35}));
     }
     if(m.state.snapshot.elapsed>.6&&m.roster.players.every(p=>p.connected)&&(m.seat!==1||m.lastSeq===1))done.add(this.n);
     if(done.size===8)process.exit(0);
   }
 }
 const rooms=JSON.parse(process.argv[3]);
 for(let n of rooms.length?[7,0,6,1,5,2,4,3]:[0,1,2,3,4,5,6,7]){
   const p=new Peer();p.n=n;
   queue.route('user'+n,p,{...config,matchId:rooms.find(r=>r.users.includes('user'+n))?.id});
 }
 assert.equal(new Set(ids).size,2);
 assert.throws(()=>create('overflow',[],()=>{}),/capacity/);
 setTimeout(()=>{console.error([...done]);process.exit(2)},30000);
}else test('two concurrent RC1 referees survive process exit and recover eight seats and accepted sequences',
 {skip:!process.env.AFP_FOUR_HTML},async t=>{
 const dir=fs.mkdtempSync(os.tmpdir()+'/four-'),path=dir+'/journal';
 t.after(()=>fs.rmSync(dir,{recursive:true,force:true}));
 async function run(rooms){
   const child=fork(__filename,['worker',JSON.stringify(rooms)],{env:{...process.env,AFP_FOUR_DB:path}});
   const [code]=await require('node:events').once(child,'exit');
   assert.equal(code,0);
 }
 await run([]);
 const db=new DatabaseSync(path);
 const rooms=db.prepare('SELECT id,setup FROM running_rooms').all().map(r=>({id:r.id,users:JSON.parse(r.setup).users}));
 assert.equal(rooms.length,2);
 await run(rooms);
 assert.equal(db.prepare('SELECT count(*) n FROM running_rooms').get().n,2);
 db.close();
});
