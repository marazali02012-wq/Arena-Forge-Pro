'use strict';
// Loopback QA only: this fixture assigns test identities, not production auth.
// No damage command is exposed on the sockets. The test advances the engine.
const assert=require('node:assert/strict'), {once}=require('node:events');
const {WebSocket,WebSocketServer}=require(process.env.QA_WS_MODULE||'ws');
const {createFourSeatRoom}=require('../kolosus-roster-probe/room.cjs');
const {createMatchState}=require('./match-state.cjs');
const ids=['test-a1','test-b1','test-a2','test-b2'],room=createFourSeatRoom(),match=createMatchState(room,{maxHp:100});
const sessions=new Map(), active=new Map();
const safe=(ws,v)=>{if(ws?.readyState===WebSocket.OPEN)ws.send(JSON.stringify(v));};
function broadcast(){const frame=match.read();for(const c of active.values())safe(c,{kind:'match',frame});}
async function run(){
 const wss=new WebSocketServer({host:'127.0.0.1',port:0});await once(wss,'listening');
 const clients=[];
 wss.on('connection',(c,req)=>{
  const id=req.url.slice(1);if(!ids.includes(id)||active.has(id)){c.close();return;}
  const prev=sessions.get(id);const r=prev?room.reconnect(id,prev.generation):room.join(id);
  if(!r.ok){c.close();return;}sessions.set(id,r);active.set(id,c);
  safe(c,{kind:'seat',seat:r.seat,team:r.team});safe(c,{kind:'match',frame:match.read()});
  c.on('message',buf=>{if(buf.toString()!=='ready')return;room.ready(id,r.generation);
    if(match.read().phase==='waiting'&&match.start().ok)broadcast();});
  c.on('close',()=>{active.delete(id);room.disconnect(id,r.generation);});
 });
 const port=wss.address().port;
 async function open(id){
  const messages=[];const c=new WebSocket('ws://127.0.0.1:'+port+'/'+id);
  clients.push(c);c.on('message',b=>messages.push(JSON.parse(String(b))));
  await once(c,'open');await until(()=>messages.some(x=>x.kind==='seat'));return {c,messages};
 }
 async function until(fn){for(let n=0;n<100;n++){if(fn())return;await new Promise(r=>setTimeout(r,10));}throw Error('test timed out');}
 const snap=(x,t)=>x.messages.findLast(y=>y.kind==='match'&&y.frame.tick===t)?.frame;
 try{
  const peers=[];for(const id of ids)peers.push(await open(id));
  assert.deepEqual(peers.map(x=>x.messages.find(y=>y.kind==='seat').team),['A','B','A','B']);
  peers.slice(0,3).forEach(x=>x.c.send('ready'));
  await until(()=>room.snapshot().players.filter(x=>x.ready).length===3);
  assert.equal(match.read().phase,'waiting');
  peers[3].c.send('ready');
  await until(()=>peers.every(x=>snap(x,0)?.phase==='active'));
  match.applyServerFrame(1,[{seat:1,damage:18},{seat:4,damage:15}]);broadcast();
  await until(()=>peers.every(x=>snap(x,1)?.bossHp===67));
  const close=once(peers[1].c,'close');peers[1].c.close();await close;await until(()=>!active.has(ids[1]));
  const back=await open(ids[1]);
  assert.deepEqual(back.messages.find(y=>y.kind==='seat'),{kind:'seat',seat:2,team:'B'});
  await until(()=>snap(back,1)?.bossHp===67);peers[1]=back;
  match.applyServerFrame(2,[{seat:2,damage:40},{seat:3,damage:38}]);broadcast();
  await until(()=>peers.every(x=>snap(x,2)?.phase==='boss_defeated'&&snap(x,2)?.bossHp===0));
  assert.equal(match.applyServerFrame(3,[]).code,'not_active');
  console.log(JSON.stringify({clients:4,teams:['A','B','A','B'],startedAfterReady:4,allSharedHp:[100,67,0],reconnectedSeat:2,reconnectedTeam:'B',terminalTick:2,mode:'isolated loopback transport + match state only (not full battle)'}));
 }finally{for(const c of clients)c.terminate();await new Promise(r=>wss.close(r));}
}
run().catch(e=>{console.error(e);process.exitCode=1;});
