'use strict';
// Loopback fixture, read-only browser views. New frames enter only via stdio.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),{once}=require('node:events'),{createInterface}=require('node:readline');
const {WebSocketServer,WebSocket}=require(process.env.QA_WS_MODULE||'ws');
const {createFourSeatRoom}=require('../kolosus-roster-probe/room.cjs');
const {createSeatViews}=require('../kolosus-views/views.cjs');
const room=createFourSeatRoom(),views=createSeatViews(room),sessions=new Map(),active=new Map();
const idOK=id=>/^qa[1-4]$/.test(id);
const server=http.createServer((req,res)=>{
 const dest=req.url;
 if(dest==='/client.js'){res.setHeader('Content-Type','text/javascript');return res.end(fs.readFileSync(path.join(__dirname,'client.cjs')));}
 if(!idOK(dest.slice(1))){res.statusCode=404;return res.end();}
 res.setHeader('Content-Type','text/html; charset=utf-8');res.end(fs.readFileSync(path.join(__dirname,'viewer.html')));
});
const wss=new WebSocketServer({server});let coords=new Map();
function deliver(id,ws){
 const packet=views.read(id,sessions.get(id).generation);
 if(packet.ok&&ws.readyState===WebSocket.OPEN){
  const v=packet.view;v.field.units=v.field.units.map(u=>({...u,x:coords.get(u.id)}));
  ws.send(JSON.stringify(v));
 }
}
wss.on('connection',(ws,req)=>{
 const id=req.url.slice(4);
 if(!idOK(id)||active.has(id)){ws.close();return;}
 const prev=sessions.get(id),p=prev?room.reconnect(id,prev.generation):room.join(id);
 if(!p.ok){ws.close();return;}
 sessions.set(id,p);active.set(id,ws);
 if(!prev)room.ready(id,p.generation);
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
   const f=JSON.parse(line),next=new Map();
   for(const u of f.units){
    if(!Number.isFinite(u.x)||u.x<0||u.x>1)throw Error('invalid x');
    next.set(u.id,u.x);
   }
   const p=views.publish(f);if(!p.ok)throw Error(p.code);
   coords=next;
   for(const [id,ws] of active)deliver(id,ws);
   console.log(JSON.stringify(p));
  }
 }finally{r.close();for(const ws of active.values())ws.terminate();wss.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
