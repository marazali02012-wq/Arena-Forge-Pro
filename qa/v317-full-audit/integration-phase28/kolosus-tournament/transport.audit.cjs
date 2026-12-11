'use strict';
// Actual loopback HTTP + WebSocket + disposable PostgreSQL integration of our
// tournament modules. NOT the private production relay or the combat engine.
// Identity tokens, battle outcome receipts, and room probe packets are fixtures.
const {test}=require('node:test'),a=require('node:assert/strict'),http=require('node:http');
const {once}=require('node:events'),{execFile}=require('node:child_process'),{promisify}=require('node:util');
const {WebSocket,WebSocketServer}=require('ws');
const {queueStore,createApi}=require('./queue-api.cjs'),{createRouting}=require('./room-routing.cjs');
const {createResultReader,createResultPump}=require('./verified-result-pump.cjs');
const exec=promisify(execFile),q=x=>"'"+String(x).replace(/'/g,"''")+"'",lit=x=>q(JSON.stringify(x))+'::jsonb';
const uid=i=>'40000000-0000-0000-0000-'+String(i).padStart(12,'0');
async function sql(s,role='service_role'){
 const {stdout}=await exec('psql',['-X','-qAt','-v','ON_ERROR_STOP=1','-c','SET ROLE '+role+'; '+s],{timeout:10000});
 const v=stdout.trim();return v==='t'?true:v==='f'?false:!v?null:/^[0-9a-f-]{36}$/i.test(v)?v:JSON.parse(v);
}
const admin={rpc:async(name,args)=>{try{return{data:await sql('SELECT public.'+name+'('+Object.entries(args).map(([k,v])=>k+' => '+(typeof v==='object'?lit(v):typeof v==='number'?v:q(v))).join(',')+')'),error:null};}catch(e){return{data:null,error:{message:e.stderr||e.message}};}}};
const store=queueStore(admin),reader=createResultReader(admin);
const drain=createResultPump({store,reader});
const identities=new Map(Array.from({length:5},(_,i)=>['qa-token-'+i,{id:uid(i+1),isGuest:false}]));
async function authenticate(token){const u=identities.get(token);if(!u)throw Error('invalid_token');return u;}
function inbox(ws){
 const packets=[],waiters=new Set();
 ws.on('message',buf=>{const m=JSON.parse(buf.toString());packets.push(m);for(const cb of [...waiters])cb();});
 function take(type,predicate=()=>true){return new Promise((resolve,reject)=>{
  const timeout=setTimeout(()=>{waiters.delete(poll);reject(Error('packet_timeout:'+type));},5000);
  function poll(){const i=packets.findIndex(x=>x.type===type&&predicate(x));if(i<0)return;clearTimeout(timeout);waiters.delete(poll);resolve(packets.splice(i,1)[0]);}
  waiters.add(poll);poll();
 });}
 return {packets,take};
}
test('4 real WebSockets: persistent queue -> two isolated semifinals -> wait -> one final -> champion (fixture outcomes)',{timeout:90000},async()=>{
 const active=new Map(),sockets=new Set(),clients=new Set(),opened=[];
 const send=(ws,type,payload={})=>{if(ws.readyState===WebSocket.OPEN)ws.send(JSON.stringify({type,...payload}));};
 const json=(res,status,body)=>{res.writeHead(status,{'Content-Type':'application/json'});res.end(JSON.stringify(body));};
 const api=createApi({store,authenticate,json});
 const server=http.createServer((req,res)=>{void api(req,res).catch(()=>json(res,503,{error:'fixture_http_failed'}));});
 const wss=new WebSocketServer({server,path:'/ws'});
 const route=createRouting({store,isOpen:s=>s.readyState===WebSocket.OPEN,isBusy:id=>[...active.values()].some(r=>r.players.some(p=>p.user.id===id)),
  notify:send,openRoom:async x=>{
   const r=await admin.rpc('afp_kt_candidate_claim_room',{p_tournament:x.tournamentId,p_match:x.matchId,p_players:x.players.map(p=>p.user.id)});
   if(r.error||r.data!==true)throw Error('room_claim_denied');
   const room={id:x.matchId,tournamentId:x.tournamentId,players:x.players,round:x.round};
   active.set(room.id,room);opened.push(room.id);
   for(const p of room.players){p.ws.room=room;send(p.ws,'match_found',{roomId:room.id,round:room.round,opponent:room.players.find(z=>z!==p).user.id,partySize:2});}
   return room;
  }});
 wss.on('connection',ws=>{sockets.add(ws);ws.on('close',()=>{route.cancel(ws);sockets.delete(ws);});ws.on('message',buf=>{void (async()=>{
  try{
   const m=JSON.parse(buf.toString());
   if(m.type==='hello'&&!ws.user){ws.user=await authenticate(m.token);const r=await route.join(ws.user,ws,m.matchId);if(r.status==='waiting')send(ws,'waiting',{matchId:r.matchId});return;}
   if(m.type==='probe'&&ws.room&&active.get(ws.room.id)===ws.room){for(const p of ws.room.players)if(p.ws!==ws)send(p.ws,'probe',{roomId:ws.room.id,value:m.value});send(ws,'probe_ack',{roomId:ws.room.id});return;}
   throw Error('unsupported_or_unassigned');
  }catch(e){send(ws,'error',{error:String(e.message)});}
 })();});});
 server.listen(0,'127.0.0.1');await once(server,'listening');
 const port=server.address().port,base='http://127.0.0.1:'+port;
 async function request(i,op,method=op==='state'?'GET':'POST'){
  const r=await fetch(base+'/api/v1/kolosus/'+op,{method,headers:{authorization:'Bearer qa-token-'+i},signal:AbortSignal.timeout(10000)});
  return {status:r.status,body:await r.json()};
 }
 async function connect(i,matchId){
  const ws=new WebSocket('ws://127.0.0.1:'+port+'/ws');clients.add(ws);
  const box=inbox(ws);await once(ws,'open');ws.send(JSON.stringify({type:'hello',token:'qa-token-'+i,matchId}));
  return {ws,...box,send:m=>ws.send(JSON.stringify(m))};
 }
 async function state(i){const r=await request(i,'state');a.equal(r.status,200);return r.body.state;}
 function index(id){return Number(id.slice(-12))-1;}
 async function finish(room,winner){
  active.delete(room.id);for(const p of room.players)p.ws.close(1000,'fixture match ended');
  const receipt={verified:true,confirmed:true,kind:'server_verified',resultId:'transport-fixture:'+room.id,matchId:room.id,tournamentId:room.tournamentId,players:room.players.map(p=>p.user.id),outcome:'win',winner};
  // Only the independent QA verifier role inserts this synthetic receipt.
  await a.rejects(()=>sql('SELECT public.afp_kt_candidate_verified_put('+lit(receipt)+')'),/permission denied/);
  a.equal(await sql('SELECT public.afp_kt_candidate_verified_put('+lit(receipt)+')','afp_kt_verifier'),true);
  a.equal((await drain()).failed,0);
 }
 try{
  const joined=await Promise.all([0,1,2,3].map(i=>request(i,'join')));a.ok(joined.every(x=>x.status===200));
  const views=await Promise.all([0,1,2,3].map(state));a.equal(new Set(views.map(v=>v.tournamentId)).size,1);a.equal(new Set(views.map(v=>v.match.id)).size,2);
  a.ok(views.every(v=>v.status==='ready'&&v.queueCount===4));
  const wrong=await connect(4,views[0].match.id);a.match((await wrong.take('error')).error,/not_found|not_authorized/);wrong.ws.close();
  const cs=await Promise.all(views.map((v,i)=>connect(i,v.match.id)));
  for(let i=0;i<4;i++){const p=await cs[i].take('match_found');a.equal(p.roomId,views[i].match.id);a.equal(p.opponent,views[i].match.opponent);a.equal(p.partySize,2);}
  a.equal(active.size,2);a.equal(new Set(opened).size,2);
  for(let i=0;i<4;i++)cs[i].send({type:'probe',value:'packet-from-'+i});
  for(let i=0;i<4;i++){const peer=index(views[i].match.opponent);const p=await cs[i].take('probe');a.equal(p.value,'packet-from-'+peer);a.equal(p.roomId,views[i].match.id);await cs[i].take('probe_ack');a.equal(cs[i].packets.filter(x=>x.type==='probe').length,0);}
  cs[0].send({type:'battle_result',winner:uid(1)});a.match((await cs[0].take('error')).error,/unsupported/);
  const [first,second]=[...active.values()],w1=first.players[0].user.id,w2=second.players[0].user.id;
  await finish(first,w1);a.equal((await state(index(w1))).status,'waiting');a.equal((await state(index(first.players[1].user.id))).status,'eliminated');a.equal((await state(index(w2))).status,'ready');a.equal(active.size,1);
  await finish(second,w2);const finals=await Promise.all([state(index(w1)),state(index(w2))]);
  a.equal(finals[0].match.id,finals[1].match.id);a.equal(finals[0].match.round,'final');a.equal(finals[1].match.round,'final');
  const fc=await Promise.all([connect(index(w1),finals[0].match.id),connect(index(w2),finals[1].match.id)]);
  for(const c of fc)a.equal((await c.take('match_found')).roomId,finals[0].match.id);
  a.equal(active.size,1);a.equal(opened.length,3);a.equal(new Set(opened).size,3);
  const final=[...active.values()][0];await finish(final,w2);
  const champion=await state(index(w2));a.equal(champion.status,'champion');a.equal(champion.champion,w2);a.equal((await state(index(w1))).status,'eliminated');
  const done=await store.load(champion.tournamentId);a.equal(done.matches.filter(m=>m.round==='final').length,1);a.equal(done.rewardIntent.status,'pending_policy');a.equal((await drain()).applied,0);
  console.log('TRANSPORT PASS: 4 actual sockets, 2 disjoint semifinal IDs, 3 unique room claims, one champion; synthetic receipts only');
 }finally{
  for(const c of clients)c.terminate();for(const s of sockets)s.terminate();
  await new Promise(resolve=>wss.close(()=>resolve()));server.closeAllConnections?.();await new Promise(resolve=>server.close(()=>resolve()));
 }
});
