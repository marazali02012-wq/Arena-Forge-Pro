'use strict';
// Actual Node WebSocket transport; only the socket destination and browser globals are QA fixtures.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const [html,endpoint,scenario]=process.argv.slice(2);
const s=fs.readFileSync(html,'utf8'),marker='<script id="AFP_MULTIMODE_ONLINE_FOUNDATION_V1">';
const begin=s.indexOf(marker)+marker.length,end=s.indexOf('</script>',begin);assert(begin>=marker.length&&end>begin);
const script=new vm.Script(s.slice(begin,end));
const wait=(ms)=>new Promise(r=>setTimeout(r,ms));
async function until(fn,ms=7000){const end=Date.now()+ms;while(Date.now()<end){if(fn())return;await wait(25);}throw Error('timeout');}
function make(id){
 const events=[],sockets=[];const w={addEventListener(){},removeEventListener(){},dispatchEvent(){}};
 const storage=new Map([['afpSupabaseSessionV1',JSON.stringify({access_token:'fixture-'+id})]]);
 class LocalSocket extends WebSocket{constructor(url){assert.equal(url,'wss://arena-forge-online-server.onrender.com/ws');super(endpoint);sockets.push(this);}}
 const c=vm.createContext({window:w,document:{querySelector(){return {content:'v3.60.316'}},addEventListener(){},removeEventListener(){},visibilityState:'visible'},localStorage:{removeItem:k=>storage.delete(k),getItem:k=>storage.get(k)??null,setItem:(k,v)=>storage.set(k,v)},crypto:require('node:crypto').webcrypto,WebSocket:LocalSocket,URL,CustomEvent:class{},console,Date,setTimeout,clearTimeout,setInterval,clearInterval});
 script.runInContext(c);const net=w.AFPModeNetworkV1;const conn=net.connect('arena',{accessToken:'fixture-'+id});
 for(const type of ['reconnecting','rejoin_ok','battle_action','battle_state','close','protocol_error'])conn.on(type,p=>events.push({type,p}));
 return {w,net,conn,events,sockets};
}
(async()=>{const clients=[make('one'),make('two')];try{
 await Promise.all(clients.map(async c=>{const m=await c.conn.ready;assert.equal(m.roomId,'qa-room');c.w.__AFPOnlineMatchConnection=c.conn;c.w.__AFPOnlineContext={active:true,matchId:m.roomId,resultApplied:false};c.conn.sendReady();}));
 await until(()=>clients[0].events.some(x=>x.type==='reconnecting'));
 await until(()=>clients[0].events.some(x=>x.type==='rejoin_ok'));
 const resumed=clients[0].events.filter(x=>x.type==='rejoin_ok');
 // An explicitly contradictory acknowledgement must never reach listeners.
 assert.equal(resumed.length,1);assert.equal(resumed[0].p.roomId,'qa-room');assert.equal(Number(resumed[0].p.seat),1);
 assert.equal(clients[0].sockets.length,scenario==='normal'?2:3);
 clients[0].conn.sendAction('play',{cardId:1,lane:1});
 await until(()=>clients[1].events.some(x=>x.type==='battle_action'));
 const action=clients[1].events.filter(x=>x.type==='battle_action');assert.equal(action.length,1);assert.equal(action[0].p.seq,1);
 assert.equal(clients[1].sockets.length,1);assert.equal(clients[0].net.getReadiness().activeConnections,1);
 console.log(JSON.stringify({scenario,socketCounts:clients.map(c=>c.sockets.length),ack:resumed[0].p,forwarded:action.length}));
 }finally{for(const c of clients)c.conn.close();await wait(100);}})().catch(e=>{console.error(e.stack);process.exitCode=1;});
