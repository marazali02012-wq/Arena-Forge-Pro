'use strict';
// Runs the actual online-foundation script extracted from a local HTML file.
// Controlled sockets and clock; no live server, account, or reward writes.
const {test}=require('node:test'),a=require('node:assert/strict');
const {readFileSync}=require('node:fs'),vm=require('node:vm');
const html=readFileSync(process.env.EXACT_HTML,'utf8');
const marker='<script id="AFP_MULTIMODE_ONLINE_FOUNDATION_V1">';
const start=html.indexOf(marker);a.ok(start>=0);const end=html.indexOf('</script>',start);a.ok(end>start);
const script=new vm.Script(html.slice(start+marker.length,end));
function fixture(){
 let now=0,id=0;const timers=new Map(),sockets=[];
 const schedule=(fn,ms,interval=0)=>{timers.set(++id,{fn,at:now+ms,interval});return id;};
 const tick=ms=>{const target=now+ms;for(;;){const entry=[...timers].filter(([,v])=>v.at<=target).sort((x,y)=>x[1].at-y[1].at)[0];if(!entry)break;const [k,v]=entry;now=v.at;timers.delete(k);if(v.interval)timers.set(k,{...v,at:now+v.interval});v.fn();}now=target;};
 class WS{
  static OPEN=1;
  constructor(url){this.url=url;this.readyState=0;this.events=new Map();this.sent=[];sockets.push(this);}
  addEventListener(t,fn){if(!this.events.has(t))this.events.set(t,[]);this.events.get(t).push(fn);}
  emit(t,e){for(const fn of [...(this.events.get(t)||[])])fn(e);}
  open(){this.readyState=1;this.emit('open',{});}
  frame(x){this.emit('message',{data:JSON.stringify({protocolVersion:1,modeId:'arena',...x})});}
  send(x){a.equal(this.readyState,1);this.sent.push(JSON.parse(x));}
  close(code=1000,reason=''){if(this.readyState===3)return;this.readyState=3;this.emit('close',{code,reason});}
 }
 const window={addEventListener(){},removeEventListener(){},dispatchEvent(){}};
 const ctx=vm.createContext({window,document:{querySelector(){return {content:'v3.60.316'}},addEventListener(){},removeEventListener(){},visibilityState:'visible'},localStorage:{removeItem(){},getItem(){return null},setItem(){}},crypto:{getRandomValues(v){v.fill(1);}},WebSocket:WS,URL,CustomEvent:class{},console,Date:{now:()=>now},setTimeout:(fn,ms)=>schedule(fn,ms),clearTimeout:k=>timers.delete(k),setInterval:(fn,ms)=>schedule(fn,ms,ms),clearInterval:k=>timers.delete(k)});
 script.runInContext(ctx);const net=window.AFPModeNetworkV1;
 function connect(room){const c=net.connect('arena',{accessToken:'fixture'}),ws=sockets.at(-1),events=[];for(const name of ['reconnecting','rejoin_ok','close','protocol_error'])c.on(name,data=>events.push({name,data}));ws.open();ws.frame(room?{type:'match_found',roomId:room,seat:1}:{type:'queue_waiting'});return {c,ws,events};}
 function activate(c,room){window.__AFPOnlineMatchConnection=c;window.__AFPOnlineContext={active:true,matchId:room,resultApplied:false};}
 return {net,sockets,tick,connect,activate};
}
const count=(o,name)=>o.events.filter(e=>e.name===name).length;
test('queue socket cannot resume another active connection',()=>{const f=fixture(),stale=f.connect(),active=f.connect('room-B');f.activate(active.c,'room-B');stale.ws.close(1006);f.tick(500);a.equal(f.sockets.length,2);a.equal(count(stale,'reconnecting'),0);a.equal(count(stale,'close'),1);});
test('previous matched room cannot resume a new room even with old connection pointer',()=>{const f=fixture(),old=f.connect('room-A');f.activate(old.c,'room-B');old.ws.close(1006);f.tick(500);a.equal(f.sockets.length,1);a.equal(count(old,'close'),1);});
test('switching matches during retry delay cancels old rejoin',()=>{const f=fixture(),old=f.connect('room-A');f.activate(old.c,'room-A');old.ws.close(1006);const next=f.connect('room-B');f.activate(next.c,'room-B');f.tick(500);a.equal(f.sockets.length,2);a.equal(count(old,'close'),1);});
test('switching before replacement socket opens sends no old rejoin request',()=>{const f=fixture(),old=f.connect('room-A');f.activate(old.c,'room-A');old.ws.close(1006);f.tick(400);const retry=f.sockets.at(-1);const next=f.connect('room-B');f.activate(next.c,'room-B');retry.open();a.equal(retry.sent.length,0);a.equal(retry.readyState,3);a.equal(count(old,'close'),1);});
test('late rejoin acknowledgement cannot mutate a newer active match',()=>{const f=fixture(),old=f.connect('room-A');f.activate(old.c,'room-A');old.ws.close(1006);f.tick(400);const retry=f.sockets.at(-1);retry.open();a.equal(retry.sent[0].roomId,'room-A');const next=f.connect('room-B');f.activate(next.c,'room-B');retry.frame({type:'rejoin_ok',roomId:'room-A'});a.equal(count(old,'rejoin_ok'),0);a.equal(retry.readyState,3);a.equal(count(old,'close'),1);});
test('same room resumes and can send actions through replacement',()=>{const f=fixture(),old=f.connect('room-A');f.activate(old.c,'room-A');old.ws.close(1006);f.tick(400);const retry=f.sockets.at(-1);retry.open();a.equal(retry.sent[0].type,'rejoin');a.equal(retry.sent[0].roomId,'room-A');retry.frame({type:'rejoin_ok',roomId:'room-A'});a.equal(count(old,'rejoin_ok'),1);old.c.sendAction('play',{cardId:1});a.equal(retry.sent.at(-1).type,'action');a.equal(f.net.getReadiness().activeConnections,1);old.c.close();a.equal(f.net.getReadiness().activeConnections,0);});
test('intentional close does not resume',()=>{const f=fixture(),old=f.connect('room-A');f.activate(old.c,'room-A');old.c.close();f.tick(500);a.equal(f.sockets.length,1);a.equal(count(old,'close'),1);});
test('wrong room acknowledgement rejected and correct retry accepted',()=>{const f=fixture(),old=f.connect('room-A');f.activate(old.c,'room-A');old.ws.close(1006);f.tick(400);const retry=f.sockets.at(-1);retry.open();retry.frame({type:'rejoin_ok',roomId:'room-B',seat:1});a.equal(count(old,'rejoin_ok'),0);a.equal(retry.readyState,3);f.tick(1200);const next=f.sockets.at(-1);a.notEqual(next,retry);next.open();a.equal(next.sent[0].roomId,'room-A');next.frame({type:'rejoin_ok',roomId:'room-A',seat:1});a.equal(count(old,'rejoin_ok'),1);old.c.sendAction('play',{cardId:1});a.equal(next.sent.at(-1).type,'action');old.c.close();});
test('wrong seat acknowledgement cannot become the active connection',()=>{const f=fixture(),old=f.connect('room-A');f.activate(old.c,'room-A');old.ws.close(1006);f.tick(400);const retry=f.sockets.at(-1);retry.open();retry.frame({type:'rejoin_ok',roomId:'room-A',seat:2});a.equal(count(old,'rejoin_ok'),0);a.equal(retry.readyState,3);a.equal(f.net.getReadiness().activeConnections,1);old.c.close();});
test('legacy acknowledgement without optional room and seat remains compatible',()=>{const f=fixture(),old=f.connect('room-A');f.activate(old.c,'room-A');old.ws.close(1006);f.tick(400);const retry=f.sockets.at(-1);retry.open();retry.frame({type:'rejoin_ok'});a.equal(count(old,'rejoin_ok'),1);old.c.close();});
test('null room acknowledgement rejected rather than silently accepted',()=>{const f=fixture(),old=f.connect('room-A');f.activate(old.c,'room-A');old.ws.close(1006);f.tick(400);const retry=f.sockets.at(-1);retry.open();retry.frame({type:'rejoin_ok',roomId:null});a.equal(count(old,'rejoin_ok'),0);a.equal(retry.readyState,3);old.c.close();});
