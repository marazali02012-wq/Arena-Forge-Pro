'use strict';
// Actual RC host/session/room/SQLite. Simulated clock, peers and browser referee;
// does not certify real network or combat behavior.
const {test}=require('node:test'),assert=require('node:assert/strict');
const {EventEmitter}=require('node:events'),Module=require('node:module');
const fs=require('node:fs'),os=require('node:os'),path=require('node:path');
const {DatabaseSync}=require('node:sqlite');
const source=path.resolve(process.argv[2]||process.env.HOST_ROOT||'.','sunucu/kolosus/host.cjs');
const html=process.env.AFP_FOUR_HTML;
const flush=()=>new Promise(r=>setImmediate(r));
class Peer extends EventEmitter{
 readyState=1;
 send(raw){this.last=JSON.parse(raw);}
 close(){this.readyState=3;this.emit('close');}
 post(type,extra={}){this.emit('message',JSON.stringify({matchId:'room',type,...extra}));}
}
async function fixture(t){
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),'afp-rejoin-')),dbpath=path.join(dir,'journal.sqlite');
 const old={load:Module._load,now:Date.now,si:global.setInterval,ci:global.clearInterval,st:global.setTimeout,ct:global.clearTimeout};
 let now=100000,frame,verdict=null;const botBatches=[],actions=[];
 const timer=()=>({unref(){return this;}});
 Date.now=()=>now;
 global.setInterval=(fn,ms)=>{if(ms===100)frame=fn;return timer();};
 global.clearInterval=()=>{};global.setTimeout=timer;global.clearTimeout=()=>{};
 const fakePage={addInitScript:async()=>{},goto:async()=>{},async evaluate(fn,args){
   if(typeof args[0]!=='number')return;
   const [steps,play,bots]=args;if(steps)botBatches.push([...bots]);
   if(play)actions.push(play);
   return {accepted:!!play,stats:{verdict},views:[1,2,3,4].map(seat=>({seat,own:{hand:[seat]},snapshot:{elapsed:0}}))};
 }};
 Module._load=function(id,parent,...rest){
   if(parent?.filename===source){
     if(id==='playwright')return {chromium:{launch:async()=>({newPage:async()=>fakePage,close:async()=>{}})}};
     if(id==='node:http')return {createServer:()=>({listen(){},unref(){},address(){return {port:1}}})};
     if(id==='./profiles.cjs')return {gearSlots:()=>new Map(),loadProfiles:async()=>null};
   }
   return old.load.call(this,id,parent,...rest);
 };
 t.after(()=>{Module._load=old.load;Date.now=old.now;global.setInterval=old.si;global.clearInterval=old.ci;global.setTimeout=old.st;global.clearTimeout=old.ct;fs.rmSync(dir,{recursive:true,force:true});});
 const {factory}=require(source);
 const create=factory({AFP_FOUR_HTML:html,AFP_FOUR_DB:dbpath,AFP_LOCAL_QA:'1'},{rpc:async()=>({data:true})});
 const users=['a','b','c','d'],match=create('room',users,()=>{});
 function attach(id){const peer=new Peer();const entry=match.attach(id,peer);return {peer,entry};}
 const peers=users.map(id=>{const {peer,entry}=attach(id);assert.ok(entry.ok);return peer;});
 peers.forEach(p=>p.post('ready'));await flush();assert.equal(typeof frame,'function');assert.equal(peers[0].last.type,'battle_state');
 async function tick(ms){now=100000+ms;await frame();return botBatches.at(-1);}
 return {peers,attach,tick,at:ms=>{now=100000+ms;},actions,botBatches,finish:()=>{verdict={winner:'A'};},dbpath};
}
test('fast rejoin and second disconnect between ticks resets 25s grace',async t=>{
 const f=await fixture(t);f.peers[2].close();assert.deepEqual(await f.tick(0),[]);
 f.at(24900);const {peer,entry}=f.attach('c');assert.equal(entry.seat,3);peer.close();
 assert.deepEqual(await f.tick(25000),[],'bot must not inherit prior disconnect timestamp');
 assert.deepEqual(await f.tick(49999),[]);assert.deepEqual(await f.tick(50000),[3]);
});
test('ordinary disconnect still gets bot at existing 25s threshold and 3s cooldown',async t=>{
 const f=await fixture(t);f.peers[1].close();await f.tick(0);assert.deepEqual(await f.tick(24999),[]);assert.deepEqual(await f.tick(25000),[2]);assert.deepEqual(await f.tick(27999),[]);assert.deepEqual(await f.tick(28000),[2]);
});
test('flapping seat resets only its own grace, other offline seat retains bot timing',async t=>{
 const f=await fixture(t);f.peers[1].close();f.peers[2].close();await f.tick(0);f.at(24900);f.attach('b').peer.close();assert.deepEqual(await f.tick(25000),[3]);assert.deepEqual(await f.tick(50000),[2,3]);
});
test('unauthorized and duplicate live attachments do not change another seat grace',async t=>{
 const f=await fixture(t);f.peers[3].close();await f.tick(0);assert.equal(f.attach('x').entry.ok,false);assert.equal(f.attach('a').entry.ok,false);assert.deepEqual(await f.tick(25000),[4]);
});
test('same seat return rejects old socket commands and duplicate sequence',async t=>{
 const f=await fixture(t);const old=f.peers[2];old.close();await f.tick(0);const {peer,entry}=f.attach('c');assert.equal(entry.seat,3);assert.equal(entry.team,'B');
 const play={seq:1,cardId:3,lane:1,x:.25};old.post('play',play);peer.post('play',play);peer.post('play',play);await flush();assert.deepEqual(f.actions,[[3,{cardId:3,lane:1,x:.75,side:'enemy'}]]);assert.equal(peer.last.lastSeq,1);assert.deepEqual(await f.tick(30000),[]);
});
test('final verdict after rejoin produces one real SQLite receipt',async t=>{
 const f=await fixture(t);f.peers[2].close();await f.tick(0);const {peer}=f.attach('c');f.finish();await f.tick(25000);assert.deepEqual(peer.last.result,{matchId:'room',winner:'A'});
 await f.tick(26000);const db=new DatabaseSync(f.dbpath);try{const rows=db.prepare('SELECT match_id,players,winner FROM colossus_results').all();assert.equal(rows.length,1);assert.equal(rows[0].winner,'A');assert.deepEqual(JSON.parse(rows[0].players),['a','b','c','d']);assert.equal(db.prepare('SELECT count(*) n FROM running_rooms').get().n,0);}finally{db.close();}
});
