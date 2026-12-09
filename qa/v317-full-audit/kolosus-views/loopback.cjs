'use strict';
// Four independent loopback transports. Frames replay captured real V317 engine outputs.
const assert=require('node:assert/strict'),{once}=require('node:events'),fs=require('node:fs');
const {WebSocket,WebSocketServer}=require(process.env.QA_WS_MODULE||'ws');
const {createFourSeatRoom}=require('../kolosus-roster-probe/room.cjs');
const {createSeatViews}=require('./views.cjs');
const SHA='1f422eaca8033a59f7fcd5c8632d0110d4acd091fde3580c7fb80e6aa5353dd2';
const streaming=process.argv[2]==='--stream';
const qa=streaming?{width:Number(process.argv[3]),sha256:process.argv[4]}:JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
assert.equal(qa.sha256,SHA);assert.ok([740,800].includes(qa.width));
async function* input(){
 if(streaming){
  const rl=require('node:readline').createInterface({input:process.stdin});
  try{for await(const line of rl){if(line==='end')break;yield JSON.parse(line);}}finally{rl.close();}
 }else{
  assert.equal(qa.trace.length,4);assert.equal(qa.pageErrors.length,0);
  yield qa.trace[0].before;
  for(const s of qa.trace)yield s.after;
 }
}
const room=createFourSeatRoom(),views=createSeatViews(room), ids=['local-a1','local-b1','local-a2','local-b2'];
const sessions=new Map(),active=new Map(),clients=[];
function send(ws,m){if(ws.readyState===WebSocket.OPEN)ws.send(JSON.stringify(m));}
function toPeer(id,ws){
 const r=views.read(id,sessions.get(id).generation);
 if(r.ok)send(ws,r.view);
}
async function until(test){for(let i=0;i<200;i++){if(test())return;await new Promise(r=>setTimeout(r,8));}throw Error('wait timeout');}
async function main(){
 const server=new WebSocketServer({host:'127.0.0.1',port:0});await once(server,'listening');
 server.on('connection',(ws,req)=>{
  const id=req.url.slice(1);if(!ids.includes(id)||active.has(id)){ws.close();return;}
  const old=sessions.get(id),s=old?room.reconnect(id,old.generation):room.join(id);
  if(!s.ok){ws.close();return;}sessions.set(id,s);active.set(id,ws);
  if(!old)room.ready(id,s.generation);
  toPeer(id,ws);
  ws.on('close',()=>{active.delete(id);room.disconnect(id,s.generation);});
 });
 async function connect(id){
  const ws=new WebSocket('ws://127.0.0.1:'+server.address().port+'/'+id);const frames=[];
  clients.push(ws);ws.on('message',b=>frames.push(JSON.parse(String(b))));
  await once(ws,'open');await until(()=>active.has(id));return {ws,frames};
 }
 function assertView(v,i,f,revision){
  assert.deepEqual(v,{revision,field:{deployed:f.deployed,units:f.units},player:{seat:i+1,team:i%2?'B':'A',...f.seats[i]}});
 }
 try {
  const peers=[];for(const id of ids)peers.push(await connect(id));
  let revision=0,last=null;
  for await(const f of input()){
   revision++;last=f;
   assert.equal(views.publish({...f,revision}).ok,true);
   for(const [id,ws] of active)toPeer(id,ws);
   await until(()=>peers.every(p=>p.frames.at(-1)?.revision===revision));
   peers.forEach((p,i)=>assertView(p.frames.at(-1),i,f,revision));
   if(revision===3){
    const lost=peers[1].ws;const close=once(lost,'close');lost.close();await close;await until(()=>!active.has(ids[1]));
    peers[1]=await connect(ids[1]);await until(()=>peers[1].frames.length===1);
    assertView(peers[1].frames[0],1,f,revision);
   }
   if(streaming)console.log(JSON.stringify({seenBy:peers.length,revision}));
  }
  assert.equal(revision,5);
  console.log(JSON.stringify({width:qa.width,engineSHA:SHA,clients:4,sharedRevisions:revision,finalUnits:last.units.length,privateOwnSeatOnly:true,reconnectedAtRevision:3,mode:streaming?'fresh real engine frames over four local sockets, no competitive match':'replayed actual local field trace, no live renderer or competitive match'}));
 }finally{for(const c of clients)c.terminate();await new Promise(r=>server.close(r));}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
