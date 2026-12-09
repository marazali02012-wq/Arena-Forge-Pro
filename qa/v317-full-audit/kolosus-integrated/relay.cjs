'use strict';
// Loopback fixture, browser view and intents. Trusted engine frames enter only via stdio.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),{once}=require('node:events'),{createInterface}=require('node:readline');
const {WebSocketServer,WebSocket}=require(process.env.QA_WS_MODULE||'ws');
const {createFourSeatRoom}=require('../kolosus-roster-probe/room.cjs');
const {createSeatViews}=require('../kolosus-views/views.cjs');
const {createMatchState}=require('../kolosus-match-state/match-state.cjs');
const {createCardIntake}=require('../kolosus-match-state/card-intake.cjs');
const room=createFourSeatRoom(),views=createSeatViews(room),sessions=new Map(),active=new Map();
const match=createMatchState(room,{maxHp:100}),intake=createCardIntake(room,match),seqs=new Map(),outstanding=new Map();
const idOK=id=>/^qa[1-4]$/.test(id);
const server=http.createServer((req,res)=>{
 const dest=req.url;
 if(dest==='/client.js'){res.setHeader('Content-Type','text/javascript');return res.end(fs.readFileSync(path.join(__dirname,'client.cjs')));}
 if(!idOK(dest.slice(1))){res.statusCode=404;return res.end();}
 res.setHeader('Content-Type','text/html; charset=utf-8');res.end(fs.readFileSync(path.join(__dirname,'viewer.html')));
});
const wss=new WebSocketServer({server,maxPayload:1024});let coords=new Map(),bossInfo=null,privateLabels=null;
const {validateCardLabels,forSeat}=require('../kolosus-card-labels/labels.cjs');
const {validateBossView}=require('../kolosus-shared-boss/boss.cjs');
const finish=require('../kolosus-result-flow/flow.cjs').createResultFlow(process.argv[2],process.argv[3]);
function write(ws,packet){if(ws?.readyState===WebSocket.OPEN)ws.send(JSON.stringify(packet));}
function deliver(id,ws){
 const packet=views.read(id,sessions.get(id).generation);
 if(packet.ok&&ws.readyState===WebSocket.OPEN){
  const v=packet.view;v.field.units=v.field.units.map(u=>({...u,x:coords.get(u.id)}));
  write(ws,{...v,boss:bossInfo,result:finish.read(),cardLabels:forSeat(privateLabels,v.player.seat),nextSeq:(seqs.get(v.player.seat)??0)+1,pendingOrder:outstanding.get(v.player.seat)??null});
 }
}
wss.on('connection',(ws,req)=>{
 const id=req.url.slice(4);
 if(!idOK(id)||active.has(id)){ws.close();return;}
 const prev=sessions.get(id),p=prev?room.reconnect(id,prev.generation):room.join(id);
 if(!p.ok){ws.close();return;}
 sessions.set(id,p);active.set(id,ws);
 if(!prev)room.ready(id,p.generation);
 if(match.read().phase==='waiting'&&room.snapshot().phase==='started')match.start();
 ws.on('message',b=>{
  if(finish.read()){write(ws,{kind:'queued',ok:false,code:'match_finished'});return;}
  let raw;
  try{raw=JSON.parse(String(b));}catch{return;}
  if(outstanding.has(p.seat)&&raw?.seq!==seqs.get(p.seat)){write(ws,{kind:'queued',ok:false,code:'pending'});return;}
  const receipt=intake.submit(id,p.generation,raw);
  if(receipt.ok&&!receipt.duplicate){seqs.set(p.seat,raw.seq);outstanding.set(p.seat,receipt.order);}
  write(ws,{kind:'queued',...receipt});
 });
 deliver(id,ws);
 ws.on('close',()=>{active.delete(id);room.disconnect(id,p.generation);});
});
(async()=>{
 server.listen(0,'127.0.0.1');await once(server,'listening');
 console.log(JSON.stringify({port:server.address().port}));
 const r=createInterface({input:process.stdin});
 try{
  for await(const line of r){
   if(line==='end')break;
   if(line==='check'){console.log(JSON.stringify([...active.keys()]));continue;}
   if(line==='peek'){console.log(JSON.stringify(intake.peek()));continue;}
   const f=JSON.parse(line),next=new Map();
   if(f.op==='finish'){console.log(JSON.stringify(finish.read()));continue;}
   if(f.op==='settle'){
    const pending=intake.peek();
    if(!pending||pending.order!==f.order||typeof f.ok!=='boolean'||!intake.ack(f.order))throw Error('wrong settlement');
    outstanding.delete(pending.seat);
    const id=[...sessions].find(([,p])=>p.seat===pending.seat)?.[0];
    write(active.get(id),{kind:'settled',order:pending.order,ok:f.ok,code:f.code});
    console.log('true');continue;
   }
   for(const u of f.units){
    if(!Number.isFinite(u.x)||u.x<0||u.x>1)throw Error('invalid x');
    next.set(u.id,u.x);
   }
   const b=validateBossView(f.boss);if(b===undefined)throw Error('bad boss HP');
   if(finish.read()&&b?.hp!==0)throw Error('finished boss cannot regain HP');
   const labels=validateCardLabels(f.seats.map(s=>s.hand),f.labels);
   const before=finish.read();
   let p,terminal;
   try{
    p=views.publish(f,()=>{terminal=finish.observe(f.revision,b,f.evidence);});
   }catch(err){
    // Keep the previous snapshot and queued cards; the engine may retry this revision.
    console.error('[frame commit rejected]',err.message);
    console.log(JSON.stringify({ok:false,code:'frame_commit_rejected',revision:f.revision}));
    continue;
   }
   if(!p.ok)throw Error(p.code);
   coords=next;bossInfo=b;privateLabels=labels;

   if(terminal&&!before){
    // Cancel undelivered inputs; elapsed production routing is not involved.
    while(intake.peek())intake.ack(intake.peek().order);
    outstanding.clear();
   }
   for(const [id,ws] of active)deliver(id,ws);
   console.log(JSON.stringify(p));
  }
 }finally{r.close();for(const ws of active.values())ws.terminate();wss.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
