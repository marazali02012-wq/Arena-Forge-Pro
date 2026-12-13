'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),{test}=require('node:test'),{patch}=require('./patch.cjs'),{transportPatch}=require('./transport-patch.cjs');
const raw=fs.readFileSync(process.env.AFP_HOST,'utf8'),base=patch('host.cjs',raw),candidate=transportPatch(raw);
const flush=async()=>{for(let n=0;n<80;n++)await Promise.resolve()};
async function fixture(src,{sendError=false,closeError=false,slow=false,stepError=false,terminal=false}={}){
 let tick,row=false,aborts=0,commits=0,settles=0,steps=0;
 const journal={load:async()=>[],open:async()=>{row=true},step:async()=>{commits++},finish:async()=>{settles++;row=false;return 2},abort:async()=>{aborts++;row=false}};
 const verdict={winnerSeat:1,captures:{1:0,2:0}},browser={launch:async()=>({close:async()=>{}})};
 const module={exports:{}},deps={'./referee.cjs':{compile:()=>'',openDuel:async()=>({step:async()=>{steps++;if(stepError)throw Error('renderer crash');return {verdict:terminal?verdict:null}},view:async i=>({seat:i,snapshot:{elapsed:0},own:{hand:[]}}),play:async()=>true})},'../kolosus/profiles.cjs':{gearSlots:()=>[],loadProfiles:async()=>[{},{}]},'node:crypto':{randomUUID:()=>'room',randomInt:()=>1,createHash:()=>({update(){return this},digest(){return 'a'.repeat(64)}})},playwright:{chromium:browser},'../headless/rng-split.cjs':{initFor:()=>()=>{}},'../headless/browser.cjs':{readPack:()=>({mode:'arena'}),packSource:()=>'',chromium:()=>browser}};
 new Function('require','module','console','setInterval','clearInterval',src)(k=>{if(!(k in deps))throw Error(k);return deps[k]},module,{error(){},warn(){}},fn=>{tick=fn;return 1},()=>{tick=null});
 const admin={from:()=>({select:()=>({in:async()=>({data:['a','b'].map(user_id=>({user_id,server_managed:true}))})})})};
 const host=module.exports.factory({AFP_REFEREE_ENGINE:'vm'},admin);
 const ws=i=>({nativeDuel:true,readyState:1,bufferedAmount:i===0&&slow?2*1024*1024:0,handlers:[],messages:[],once(e,f){if(e==='close')this.handlers.push(f)},send(s){const m=JSON.parse(s);if(i===0&&sendError&&m.type==='battle_state')throw Error('send failed');this.messages.push(m)},close(){if(i===0&&closeError)throw Error('close failed');this.readyState=3;for(const f of this.handlers)f()}});
 const sockets=[ws(0),ws(1)];await host.restore(journal);await host.start('arena',['a','b'].map((id,i)=>({ws:sockets[i],user:{id},trophies:1})));await flush();assert.ok(tick);await tick();await flush();
 return {row,aborts,commits,settles,steps,blocked:host.status().blocked,reserved:host.has('a'),running:!!tick,partner:sockets[1].messages.map(m=>m.type),first:sockets[0].readyState};
}
const cases=[
 ['old socket send failure deletes durable checkpoint',base,{sendError:true},r=>r.commits===1&&r.aborts===1&&!r.row],
 ['new send failure leaves match running and delivers partner state',candidate,{sendError:true},r=>r.commits===1&&r.aborts===0&&r.row&&r.running&&r.partner.includes('battle_state')&&r.first===3],
 ['new send and close failure do not stop partner',candidate,{sendError:true,closeError:true},r=>r.commits===1&&r.aborts===0&&r.running&&r.partner.includes('battle_state')],
 ['new slow peer close failure is isolated',candidate,{slow:true,closeError:true},r=>r.commits===1&&r.aborts===0&&r.running&&r.partner.includes('battle_state')],
 ['old renderer failure deletes durable checkpoint',base,{stepError:true},r=>r.aborts===1&&!r.row],
 ['new renderer failure preserves durable checkpoint and reservations',candidate,{stepError:true},r=>r.aborts===0&&r.row&&r.reserved&&r.blocked===1&&!r.running],
 ['new healthy step still delivers to partner',candidate,{},r=>r.commits===1&&r.row&&r.running&&r.partner.includes('battle_state')],
 ['new terminal payment releases seats even when close fails',candidate,{terminal:true,closeError:true},r=>r.settles===1&&!r.row&&!r.reserved&&!r.running&&r.partner.includes('battle_result')]];
for(const [name,src,opts,accept] of cases)test(name,async()=>{const r=await fixture(src,opts);assert.ok(accept(r),JSON.stringify(r))});
