'use strict';
// Private source input only. No relay source or credentials in this repository.
// node start-gate.audit.cjs /path/to/pinned/private/server.js
const fs=require('node:fs'),crypto=require('node:crypto'),a=require('node:assert/strict'),{test}=require('node:test'),{wire}=require('./wire-server.cjs');
const bytes=fs.readFileSync(process.argv[2]);
a.equal(crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex'),'324d891a17a559e8013bcda0c88279010cd46fa1');
const original=bytes.toString('utf8'),full=wire(original);
a.ok(full.edits.length>=27);const next={source:undo(full.source,full.edits.slice(27)),edits:full.edits.slice(0,27)};new Function(next.source);
let before=next.source,back=next.source;
function undo(src,edits){for(const [from,to] of [...edits].reverse()){a.equal(src.split(to).length,2);src=src.replace(to,from);}return src;}
before=undo(before,next.edits.slice(-4));back=undo(back,next.edits);a.equal(back,original);new Function(before);
if(process.argv.includes('--latest')){next.source=full.source;new Function(next.source);a.equal(undo(full.source,full.edits),original);}
function block(src,start,end){const i=src.indexOf(start),j=src.indexOf(end,i+1);a.ok(i>=0&&j>i);return src.slice(i,j);}
async function run(src,kind,tournament=true){
 const sockets=[{userId:'u1',readyState:1,roomId:'r'},{userId:'u2',readyState:1,roomId:'r'}],logs=[];
 const room={id:'r',modeId:tournament?'colossus':'arena',...(tournament?{tournamentId:'t'}:{}),recordId:kind==='missing'?null:'db',status:'ready',clients:new Map(sockets.map((s,i)=>[s.userId,{socket:s,seat:i+1}])),sockets,setups:new Map([['u1',{}]]),seats:{1:'u1',2:'u2'},seatOfUser:{u1:1,u2:2}};
 const activeRooms=new Map([['r',room]]);let resolveWrite,startedWrite;
 const writing=new Promise(r=>startedWrite=r),writeResult=new Promise(r=>resolveWrite=r);let t=1000;
 function FakeDate(...args){return new Date(...(args.length?args:[t]));}FakeDate.now=()=>t;
 const deps={KT_ENABLED:true,BATTLE_MODES:new Set(['arena']),activeRooms,WebSocket:{OPEN:1},Date:FakeDate,crypto:{randomBytes:()=>({readUInt32BE:()=>123})},adminClient:{from:()=>({update:()=>({eq:()=>{startedWrite();return writeResult;}})})},send:(ws,type,payload)=>logs.push({type,uid:ws.userId,payload}),markRoomAborted:(r,why)=>{r.status='aborted';logs.push({type:'abort',why});},dbUpdate:(r,fields)=>logs.push({type:'dbUpdate',fields}),cleanCommander:x=>x,clearTimeout:()=>{},otherSeat:i=>3-i,console:{warn:()=>{}},ktRouting:null};
 const fn=new Function(...Object.keys(deps),block(src,'async function markStarted(room) {','// ---------------------------------------------------------------- queue / room lifecycle')+'\n'+block(src,'async function handleMessage(ws, message) {',"wss.on('connection'")+'\nreturn handleMessage;')(...Object.values(deps));
 const promise=fn(sockets[1],{type:'battle_setup',commander:{}});
 if(kind!=='missing'){
  await writing;
  if(kind==='leave'){room.status='aborted';room.clients.delete('u1');sockets[0].readyState=3;}
  if(kind==='closing')sockets[0].readyState=2;
  if(kind==='removed')activeRooms.delete('r');
  if(kind==='replaced')room.clients.set('u1',{seat:1,socket:{userId:'u1',readyState:1}});
  t+=9000;resolveWrite({error:kind==='permission'?{message:'permission denied for table afp_mode_matches'}:kind==='dbfail'?{message:'write failed'}:null});
 }
 await promise;
 return {status:room.status,recordId:room.recordId,battleStarts:logs.filter(x=>x.type==='battle_start').length,startAt:room.startAtMs,abortWrites:logs.filter(x=>x.type==='dbUpdate'&&x.fields.status==='aborted').length,logs:logs.map(x=>x.type)};
}
for(const kind of ['leave','closing','removed','replaced','missing','permission','dbfail','success'])test('Kolosus '+kind,{timeout:3000},async()=>{
 const old=await run(before,kind),result=await run(next.source,kind);
 if(kind==='success'){a.equal(result.status,'started');a.equal(result.battleStarts,2);a.equal(result.startAt,13500);a.equal(old.startAt,4500);}
 else{a.equal(result.status,'aborted');a.equal(result.battleStarts,0);if(kind!=='dbfail'){a.equal(old.status,'started');a.equal(old.battleStarts,2);}if(kind==='leave')a.equal(result.abortWrites,1);}
 console.log(JSON.stringify({kind,old,result}));
});
for(const kind of ['leave','closing','removed','replaced','dbfail'])test('Arena aborts pending start: '+kind,{timeout:3000},async()=>{
 const old=await run(before,kind,false),result=await run(next.source,kind,false);
 if(kind!=='dbfail')a.equal(old.status,'started');
 a.equal(result.status,'aborted');
 a.equal(result.battleStarts,0);
 if(kind==='leave')a.equal(result.abortWrites,1);
});
for(const kind of ['success','permission','missing'])test('Arena still starts: '+kind,{timeout:3000},async()=>{
 const result=await run(next.source,kind,false);
 a.equal(result.status,'started');
 a.equal(result.battleStarts,2);
 a.equal(result.recordId,kind==='success'?'db':null);
 a.equal(result.startAt,kind==='missing'?4500:13500);
});
