'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),{test}=require('node:test'),{patch}=require('./combined-patch.cjs');
const base=fs.readFileSync(process.env.AFP_HOST,'utf8'),candidate=patch(base);
const flush=async()=>{for(let n=0;n<80;n++)await Promise.resolve()};
async function fixture(src,{saved=false,engineId='vm-sim-v1',badDigest=false,failLaunch=false,openError=false,dropDuringOpen=false,stepError=false,terminal=false}={}){
 let tick,releaseOpen,opening=false,row=saved,aborts=0,settles=0,launched=0,opened,err;
 const gate=new Promise(r=>releaseOpen=r),verdict=terminal?{winnerSeat:1,captures:{1:0,2:0}}:null;
 const journal={load:async()=>saved?[{id:'room',mode:'arena',seed:1,users:['a','b'],profiles:[{},{}],stage:[1,1],events:badDigest?[null]:[],digest:badDigest?'b'.repeat(64):null,engineId}]:[],open:async(id,s)=>{opened=s;opening=true;await gate;row=true;if(openError)throw Error('lost open ACK')},step:async()=>{if(stepError)throw Error('lost step ACK')},finish:async()=>{settles++;row=false;return 2},abort:async()=>{aborts++;row=false}};
 const browser={launch:async()=>{launched++;if(failLaunch)throw Error('launch failure');return {close:async()=>{}}}};
 const module={exports:{}},deps={'./referee.cjs':{compile:()=>'',openDuel:async()=>({step:async()=>({verdict}),view:async i=>({seat:i}),play:async()=>true})},'../kolosus/profiles.cjs':{gearSlots:()=>[],loadProfiles:async()=>[{},{}]},'node:crypto':{randomUUID:()=>'room',randomInt:()=>1,createHash:()=>({update(){return this},digest(){return 'a'.repeat(64)}})},playwright:{chromium:browser},'../headless/browser.cjs':{readPack:()=>({mode:'arena'}),packSource:()=>'',chromium:()=>browser}};
 new Function('require','module','console','setInterval','clearInterval',src)(k=>{if(!(k in deps))throw Error(k);return deps[k]},module,{error(){},warn(){}},fn=>{tick=fn;return 1},()=>{tick=null});
 const admin={from:()=>({select:()=>({in:async()=>({data:['a','b'].map(user_id=>({user_id,server_managed:true}))})})})};
 const host=module.exports.factory({AFP_REFEREE_ENGINE:'vm'},admin);
 const ws=()=>({nativeDuel:true,readyState:1,handlers:[],once(e,f){if(e==='close')this.handlers.push(f)},send(){},close(){this.readyState=3;for(const f of this.handlers)f()}});
 try{await host.restore(journal);await flush();if(!saved){const sockets=[ws(),ws()];const start=host.start('arena',['a','b'].map((id,i)=>({ws:sockets[i],user:{id},trophies:1}))).catch(e=>{err=e.message});await flush();assert.equal(opening,true);if(dropDuringOpen)sockets[0].close();releaseOpen();await start;await flush()}if(tick&&(stepError||terminal)){await tick();await flush()}}catch(e){err=e.message}
 return {row,aborts,settles,launched,engine:opened?.engineId,err,blocked:host.status().blocked,reserved:host.has('a'),running:!!tick};
}
const cases=[
 ['baseline: lost open ACK leaves orphan',base,{openError:true},r=>r.row&&!r.reserved],
 ['baseline: close during open leaves orphan',base,{dropDuringOpen:true},r=>r.row&&!r.reserved],
 ['candidate: open ACK failure preserves reservation',candidate,{openError:true},r=>r.row&&r.reserved&&r.blocked===1&&!r.running],
 ['candidate: close during open safely cancels after ACK',candidate,{dropDuringOpen:true},r=>!r.row&&!r.reserved&&r.aborts===1&&!r.running],
 ['candidate: healthy open records engine',candidate,{},r=>r.row&&r.running&&r.engine==='vm-sim-v1'],
 ['candidate: uncertain step preserves journal',candidate,{saved:true,stepError:true},r=>r.row&&r.reserved&&r.blocked===1&&r.aborts===0],
 ['candidate: wrong engine rejected without launch',candidate,{saved:true,engineId:'chromium-wall-v1'},r=>r.err==='duel_referee_engine_mismatch'&&r.launched===0&&r.row],
 ['candidate: corrupt replay quarantined',candidate,{saved:true,badDigest:true},r=>r.row&&r.reserved&&r.blocked===1&&r.aborts===0],
 ['candidate: startup launch failure quarantined',candidate,{saved:true,failLaunch:true},r=>r.row&&r.reserved&&r.blocked===1&&r.aborts===0],
 ['candidate: healthy terminal pays once',candidate,{saved:true,terminal:true},r=>r.settles===1&&!r.row&&!r.reserved&&!r.running]];
for(const [name,src,opts,accept] of cases)test(name,async()=>{const r=await fixture(src,opts);assert.ok(accept(r),JSON.stringify(r))});
test('reject changed upstream',()=>assert.throws(()=>patch(base+'\n'),/upstream changed/));
