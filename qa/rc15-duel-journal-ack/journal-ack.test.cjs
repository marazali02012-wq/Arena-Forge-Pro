'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),{test}=require('node:test'),{patch}=require('./journal-ack-patch.cjs');
async function runCases(base,candidate){
 const flush=async()=>{for(let n=0;n<40;n++)await Promise.resolve()};
 async function fixture(source,{terminal=false,stepError=false,commitBeforeError=false,badDigest=false}={}){
  let tick=null,aborted=0,finished=0,committed=0,row=true;
  const verdict=terminal?{winnerSeat:1,captures:{1:0,2:0}}:null;
  const journal={load:async()=>[{id:'room',mode:'arena',seed:1,users:['a','b'],profiles:[{},{}],stage:[1,1],events:badDigest?[null]:[],digest:badDigest?'b'.repeat(64):null}],
    step:async()=>{if(!stepError||commitBeforeError)committed++;if(stepError)throw Error('uncertain step ACK')},
    finish:async()=>{finished++;row=false;return 2},abort:async()=>{aborted++;row=false}};
  const module={exports:{}},deps={'./referee.cjs':{compile:()=>'',openDuel:async()=>({step:async()=>({verdict}),view:async i=>({seat:i}),play:async()=>true})},'../kolosus/profiles.cjs':{gearSlots:()=>[]},'node:crypto':{createHash:()=>({update(){return this},digest(){return 'a'.repeat(64)}})},playwright:{chromium:{launch:async()=>({close:async()=>{}})}}};
  new Function('require','module','console','setInterval','clearInterval',source)(k=>{if(!(k in deps))throw Error(k);return deps[k]},module,{error(){},warn(){}},fn=>{tick=fn;return 1},()=>{tick=null});
  const host=module.exports.factory({},{});
  await host.restore(journal);await flush();
  if(!badDigest){if(!tick)throw Error('missing tick');await tick();await flush()}
  return {aborted,finished,committed,row,blocked:host.status().blocked,reserved:host.has('a'),running:!!tick};
 }
 const tests=[
 ['old: committed step with lost ACK destroys journal',base,{stepError:true,commitBeforeError:true},r=>r.committed===1&&r.aborted===1&&!r.row&&!r.reserved],
 ['candidate: committed step with lost ACK retains journal',candidate,{stepError:true,commitBeforeError:true},r=>r.committed===1&&r.aborted===0&&r.row&&r.blocked===1&&r.reserved&&!r.running],
 ['candidate: failure before commit retains last durable state',candidate,{stepError:true},r=>r.committed===0&&r.aborted===0&&r.row&&r.blocked===1&&r.reserved],
 ['candidate: healthy nonterminal tick continues',candidate,{},r=>r.committed===1&&r.aborted===0&&r.running&&r.row],
 ['candidate: corrupt digest still aborts',candidate,{badDigest:true},r=>r.aborted===1&&!r.row&&!r.reserved],
 ['candidate: terminal ACK failure still preserves',candidate,{terminal:true,stepError:true,commitBeforeError:true},r=>r.committed===1&&r.finished===0&&r.row&&r.blocked===1],
 ['candidate: healthy terminal settles once',candidate,{terminal:true},r=>r.committed===1&&r.finished===1&&!r.row&&!r.reserved&&!r.running]];
 const results=[];
 for(const [name,source,options,accept] of tests){try{const r=await fixture(source,options);results.push({name,pass:accept(r),observed:r})}catch(e){results.push({name,pass:false,error:String(e)})}}
 return results;
}
test('exact upstream host, isolated journal ACK fault scenarios',async()=>{const base=fs.readFileSync(process.env.AFP_HOST,'utf8');const results=await runCases(base,patch(base));for(const r of results)assert.equal(r.pass,true,JSON.stringify(r));console.log(JSON.stringify(results))});
