'use strict';
// Bounded single-run QA process. No public game socket or test trigger.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http');
const {fork}=require('node:child_process'),{once}=require('node:events');
const {performance,monitorEventLoopDelay}=require('node:perf_hooks');
const delay=ms=>new Promise(resolve=>setTimeout(resolve,ms));
if(process.argv[2]==='worker'){
 const Module=require('node:module'),load=Module._load;
 const fake={createClient:()=>({
  auth:{getUser:async token=>({data:{user:{id:token}}})},
  from(){const b={insert:()=>b,select:()=>b,update:()=>b,eq:()=>b,gte:()=>b,order:()=>b,
   single:async()=>({data:{id:require('node:crypto').randomUUID()}}),maybeSingle:async()=>({data:{trophies:100}}),
   limit:async()=>({data:[]}),then:r=>r({error:null})};return b},
  rpc:async()=>({error:true})
 })};
 Module._load=function(id,...args){return id==='@supabase/supabase-js'?fake:load.call(this,id,...args)};
 const lag=monitorEventLoopDelay({resolution:10});lag.enable();
 process.on('message',()=>process.send({rssMiB:Math.ceil(process.memoryUsage().rss/1048576),loopP99ms:+(lag.percentile(99)/1e6).toFixed(2)}));
 require(path.resolve('qa-stage/server.js'));
}else{
 const report={status:'starting',auth:'fixture',database:'fixture',transport:'loopback WebSocket',waves:[]};
 const ws=require('ws');
 const server=http.createServer((req,res)=>{
  if(req.url.split('?')[0]!=='/health'){res.writeHead(404);return res.end()}
  res.setHeader('Content-Type','application/json');res.setHeader('Cache-Control','no-store');res.end(JSON.stringify(report));
 });
 if(process.env.RENDER)server.listen(Number(process.env.PORT),'0.0.0.0');
 const port=24837;
 const child=fork(__filename,['worker'],{silent:true,env:{PATH:process.env.PATH,PORT:port,SUPABASE_URL:'http://127.0.0.1',SUPABASE_PUBLISHABLE_KEY:'fixture',SUPABASE_SECRET_KEY:'fixture',AFP_REJOIN_GRACE_MS:'0'}});
 child.stderr.on('data',d=>console.error(String(d).slice(0,180)));
 const pct=(arr,p)=>+arr.toSorted((a,b)=>a-b)[Math.ceil(arr.length*p)-1].toFixed(2);
 async function until(ok,ms=12000){
  const end=Date.now()+ms;
  while(!ok()){if(Date.now()>end||child.exitCode!==null)throw Error('timed_out');await delay(15)}
 }
 async function wave(n){
  report.current={clients:n,phase:'start'};
  const sockets=[],rooms=new Map(),latencies=[],startup=[],start=performance.now();
  let errors=0,received=0;
  try{
   for(let i=0;i<n;i++){
    const s=new ws('ws://127.0.0.1:'+port+'/ws');sockets.push(s);
    const send=m=>s.send(JSON.stringify(m));
    s.on('error',()=>errors++);
    s.on('open',()=>send({type:'hello',accessToken:require('node:crypto').randomUUID(),modeId:'arena',buildId:'v3.60.26',protocolVersion:1,partySize:2,clientVersionCode:322}));
    s.on('message',buf=>{
     const m=JSON.parse(buf);
     switch(m.type){
      case 'match_found':s.id=m.roomId;s.seat=m.seat;rooms.set(s.id,(rooms.get(s.id)||0)+1);send({type:'ready'});break;
      case 'room_ready':send({type:'battle_setup',commander:{hero:'korvayn',level:5,abilities:[{id:'a1',level:1},{id:'a2',level:1}],netRev:99,name:'qa',deck:['k1']}});break;
      case 'battle_start':startup.push(performance.now()-start);break;
      case 'battle_action':
       if(m.roomId!==s.id||m.seat===s.seat||!s.expected?.length){errors++;break}
       latencies.push(performance.now()-s.expected.shift());received++;break;
      case 'server_error':case 'action_rejected':errors++;break;
     }
    });
   }
   await until(()=>{Object.assign(report.current,{started:startup.length,errors});return startup.length===n},30000);
   if(rooms.size!==n/2||[...rooms.values()].some(x=>x!==2))throw Error('room_count');
   for(const s of sockets)s.expected=[];
   const action=JSON.stringify({type:'action',actionType:'playCard',payload:{cardId:'k1',heroType:'korvayn',lane:1,x:.3}});
   report.current.phase='relay';
   for(let i=0;i<20;i++){
    const sent=performance.now();
    for(const s of sockets){s.expected.push(sent);s.send(action)}
    await until(()=>{
     Object.assign(report.current,{batch:i+1,received,errors});
     if(errors)throw Error('relay_errors');
     return received===(i+1)*n;
    });
    await delay(300);
   }
   await until(()=>received===20*n);
   const stats=once(child,'message');child.send('stats');
   return {clients:n,rooms:rooms.size,received,errors,startP95ms:pct(startup,.95),batchP95ms:pct(latencies,.95),batchP99ms:pct(latencies,.99),...(await stats)[0]};
  }finally{for(const s of sockets)s.terminate()}
 }
 (async()=>{
  let ready=false;child.stdout.on('data',d=>{if(String(d).includes('listening'))ready=true});
  await until(()=>ready);report.status='running';
  for(const n of [8,32,64]){
   const row=await wave(n);report.waves.push(row);
   if(row.errors)throw Error('relay_errors');
   await delay(500);
  }
  delete report.current;report.status='passed';
 })().catch(e=>{report.status='failed';report.error=e.message;process.exitCode=1})
 .finally(()=>{child.kill();console.log(JSON.stringify(report))});
}
