'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),{test}=require('node:test'),{patch}=require('./engine-pin-patch.cjs');
async function runCases(base,candidate){
 const flush=async()=>{for(let n=0;n<40;n++)await Promise.resolve()};
 async function fixture(source,{vm=true,engineId,empty=false,start=false}={}){
  let tick=null,aborted=0,launched=0,opened=null,err=null;
  const journal={load:async()=>empty?[]:[{id:'room',mode:'arena',seed:1,users:['a','b'],profiles:[{},{}],stage:[1,1],events:[],digest:null,engineId}],open:async(id,setup)=>{opened=setup},abort:async()=>{aborted++}};
  const browser={launch:async()=>{launched++;return {close:async()=>{}}}};
  const module={exports:{}},deps={'./referee.cjs':{compile:()=>'',openDuel:async()=>({step:async()=>({verdict:null}),view:async i=>({seat:i}),play:async()=>true})},'../kolosus/profiles.cjs':{gearSlots:()=>[],loadProfiles:async()=>[{},{}]},'node:crypto':{randomUUID:()=>'new-room',randomInt:()=>1,createHash:()=>({update(){return this},digest(){return 'a'.repeat(64)}})},playwright:{chromium:browser},'../headless/browser.cjs':{readPack:()=>({mode:'arena'}),packSource:()=>'',chromium:()=>browser}};
  new Function('require','module','console','setInterval','clearInterval',source)(k=>{if(!(k in deps))throw Error(k);return deps[k]},module,{error(){},warn(){}},fn=>{tick=fn;return 1},()=>{tick=null});
  const admin={from:()=>({select:()=>({in:async()=>({data:['a','b'].map(user_id=>({user_id,server_managed:true}))})})})};
  const host=module.exports.factory(vm?{AFP_REFEREE_ENGINE:'vm'}:{},{...admin});
  try{await host.restore(journal);await flush();if(start){const ws=()=>({nativeDuel:true,readyState:1,once(){},send(){},close(){}});await host.start('arena',['a','b'].map(id=>({ws:ws(),user:{id},trophies:1})));await flush()}}catch(e){err=e.message}
  return {err,aborted,launched,opened:opened?.engineId??null,reserved:host.has('a'),running:!!tick};
 }
 const tests=[
 ['old permits cross-engine replay',base,{engineId:'chromium-wall-v1'},r=>r.launched===1&&!r.err],
 ['VM refuses Chromium journal before launch',candidate,{engineId:'chromium-wall-v1'},r=>r.err==='duel_referee_engine_mismatch'&&r.launched===0&&r.aborted===0],
 ['Chromium refuses VM journal before launch',candidate,{vm:false,engineId:'vm-sim-v1'},r=>r.err==='duel_referee_engine_mismatch'&&r.launched===0&&r.aborted===0],
 ['untagged journal retained for operator review',candidate,{},r=>r.err==='duel_referee_engine_mismatch'&&r.launched===0&&r.aborted===0],
 ['VM journal resumes with VM',candidate,{engineId:'vm-sim-v1'},r=>!r.err&&r.launched===1&&r.running],
 ['Chromium journal accepted by matching type',candidate,{vm:false,engineId:'chromium-wall-v1'},r=>!r.err&&r.launched===1&&r.running],
 ['empty journal starts normally',candidate,{empty:true},r=>!r.err&&r.launched===0&&!r.reserved],
 ['new VM journal stores engine type',candidate,{empty:true,start:true},r=>!r.err&&r.opened==='vm-sim-v1'&&r.running],
 ['new Chromium journal stores engine type',candidate,{vm:false,empty:true,start:true},r=>!r.err&&r.opened==='chromium-wall-v1'&&r.running]];
 const out=[];for(const [name,source,options,accept] of tests){try{const r=await fixture(source,options);out.push({name,pass:accept(r),observed:r})}catch(e){out.push({name,pass:false,error:String(e)})}}return out;
}
test('duel engine type must match journal before replay',async()=>{const base=fs.readFileSync(process.env.AFP_HOST,'utf8');const results=await runCases(base,patch(base));for(const r of results)assert.equal(r.pass,true,JSON.stringify(r));console.log(JSON.stringify(results))});
