'use strict';
// Real loopback sockets using the existing M01-only pilot and local test identities.
const assert=require('node:assert/strict');
const {once}=require('node:events');
const {test}=require('node:test');
const {setTimeout:delay}=require('node:timers/promises');
const {WebSocket,WebSocketServer}=require('ws');
const {Session,ids,MAX_TICKS}=require('./colossus-session.cjs').loadSession(process.env.EXACT_HTML);

test('four sockets play the boss objective and recover one terminal verdict per seat', {timeout:20000}, async t=>{
 const users=['a1','a2','b1','b2'];
 const cardId='af37_kilicli_asker';
 const deck=[cardId,...ids.filter(id=>id!==cardId).slice(0,11)];
 const stats={hp:100,atk:20,speed:.012,mass:100,power:20,period:1,level:1};
 const session=new Session({roomId:'socket-pilot',userIds:users,rosters:Object.fromEntries(users.map(user=>[user,ids])),
  statsFor:user=>user.startsWith('a')?{...stats,hp:300,atk:100}:stats,seed:1});
 const clients=new Map();
 const sockets=new Map();
 const errors=[];
 const server=new WebSocketServer({host:'127.0.0.1',port:0});
 let nextSocket=0;
 t.after(()=>{
  for(const ws of server.clients)ws.terminate();
  for(const ws of clients.values())ws.terminate();
  return new Promise(resolve=>server.close(resolve));
 });
 await once(server,'listening');
 function deliver(events){
  for(const {socket,frame} of events){
   const ws=sockets.get(socket);
   if(ws?.readyState===WebSocket.OPEN)ws.send(JSON.stringify(frame));
  }
 }
 server.on('connection',(ws,request)=>{
  const id='socket-'+(++nextSocket);
  sockets.set(id,ws);
  try{deliver(session.connect(id,request.headers['x-qa-seat'],Number(request.headers['x-qa-cursor']??0)));}
  catch(error){errors.push(error.message);ws.close();return;}
  ws.on('message',raw=>{
   try{deliver(session.receive(id,JSON.parse(raw)));}
   catch(error){errors.push(error.message);}
  });
  ws.on('close',()=>{sockets.delete(id);deliver(session.disconnect(id));});
 });
 async function until(check){
  for(let i=0;i<250;i++){if(check())return;await delay(10);}
  assert.fail('timed out waiting for frame: '+errors.join(', '));
 }
 async function connect(user,cursor=0){
  const ws=new WebSocket('ws://127.0.0.1:'+server.address().port,{headers:{'x-qa-seat':user,'x-qa-cursor':String(cursor)}});
  const frames=[];
  ws.on('message',raw=>frames.push(JSON.parse(raw)));
  clients.set(user,ws);
  await once(ws,'open');
  return {ws,frames,send:frame=>ws.send(JSON.stringify(frame))};
 }

 const seats=await Promise.all(users.map(user=>connect(user)));
 await until(()=>seats.every(seat=>seat.frames.some(f=>f.type==='matched')));
 for(const seat of seats)seat.send({type:'ready'});
 await until(()=>seats.every(seat=>seat.frames.some(f=>f.state?.phase==='setup')));
 for(const seat of seats)seat.send({type:'setup',data:{deck}});
 await until(()=>seats.every(seat=>seat.frames.some(f=>f.type==='pilot_snapshot')));
 for(let i=0;i<seats.length;i++){
  const seat=seats[i];
  const card=seat.frames.find(f=>f.type==='pilot_snapshot').own.hand.find(c=>c.type===cardId);
  assert(card);
  seat.send({type:'command',sequence:1,data:{type:'play',cardId:card.id,lane:i%2,x:.4}});
  await until(()=>seats.every(peer=>peer.frames.filter(f=>f.type==='command').length===i+1));
 }
 seats[3].ws.close();
 await until(()=>sockets.size===3);
 seats[3]=await connect(users[3],4);
 await until(()=>seats[3].frames.some(f=>f.type==='rejoined'&&f.player.seat===4));

 let frames,damaged=false;
 for(let i=0;i<MAX_TICKS&&session.phase()==='started';i++){
  frames=session.tick();
  const boss=frames.find(x=>x.frame.type==='pilot_snapshot').frame.shared.objective;
  damaged||=boss.hp<boss.maxHp;
 }
 assert(damaged);
 assert.equal(session.phase(),'ended');
 deliver(frames);
 await until(()=>seats.every(seat=>seat.frames.some(f=>f.type==='battle_end')));
 const terminalFingerprints=new Set();
 for(const seat of seats){
  const terminal=seat.frames.findLast(f=>f.type==='pilot_snapshot');
  assert.deepEqual(terminal.shared.result,{winner:'A',reason:'control_target'});
  terminalFingerprints.add(terminal.fingerprint);
  const result=seat.frames.filter(f=>f.type==='battle_end');
  assert.equal(result.length,1);
  assert.deepEqual(result[0].result,{winner:'A',reason:'control_target'});
 }
 assert.equal(terminalFingerprints.size,1);
 t.diagnostic('terminal fingerprint '+terminalFingerprints.values().next().value);
 assert.deepEqual(errors,[]);
});
