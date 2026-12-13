'use strict';
const {test}=require('node:test'),assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs'),crypto=require('node:crypto');
const {patch}=require('./terminal-patch.cjs');
const base=fs.readFileSync(process.argv[2]||process.env.AFP_HOST,'utf8');
const candidate=patch(base);
const verdict={winnerSeat:1,captures:{1:0,2:0}},view=i=>({seat:i,snapshot:{elapsed:1},own:{hand:[]}});
function digest(out){return crypto.createHash('sha256').update(JSON.stringify({out,views:[view(1),view(2)]})).digest('hex')}
async function fixture(source,{terminal=true,wrong=false,finishError=false,stepError=false,liveTick=false}={}){
 let steps=0,tick=null,finished=0,aborted=0;
 const module={exports:{}},out={verdict:terminal?verdict:null};
 const saved={id:'room',mode:'arena',seed:1,users:['a','b'],profiles:[{},{}],stage:[1,1],events:liveTick?[]:[null],digest:wrong?'0'.repeat(64):digest(out)};
 const journal={load:async()=>[saved],step:async()=>{if(stepError)throw Error('lost ACK')},finish:async(id,winner,captures)=>{assert.equal(id,'room');assert.equal(winner,1);assert.equal(JSON.stringify(captures),'[0,0]');finished++;if(finishError)throw Error('lost finish ACK');return 2},abort:async()=>{aborted++}};
 const browser={close:async()=>{}};
 const deps={'./referee.cjs':{compile:()=>'',openDuel:async()=>({step:async()=>{steps++;return out},view:async i=>view(i),play:async()=>true})},'../kolosus/profiles.cjs':{gearSlots:()=>[]},'playwright':{chromium:{launch:async()=>browser}},'node:crypto':crypto};
 vm.runInNewContext(source,{module,require:k=>{if(!(k in deps))throw Error(k);return deps[k]},console:{warn(){},error(){}},setInterval:f=>{tick=f;return 1},clearInterval:()=>{tick=null}});
 const host=module.exports.factory({},{});
 await host.restore(journal);
 for(let i=0;i<8;i++)await new Promise(setImmediate);
 if(liveTick){assert(tick);tick();for(let i=0;i<8;i++)await new Promise(setImmediate)}
 return {finished,aborted,steps,blocked:host.status().blocked,reserved:host.has('a'),hasTick:!!tick};
}
test('old host demonstrably aborts a valid terminal replay',async()=>{const r=await fixture(base);assert.equal(r.finished,0);assert.equal(r.aborted,1)});
test('candidate settles a valid terminal replay exactly once',async()=>{const r=await fixture(candidate);assert.equal(r.finished,1);assert.equal(r.aborted,0);assert.equal(r.reserved,false);assert.equal(r.hasTick,false)});
test('digest mismatch stays rejected',async()=>{const r=await fixture(candidate,{wrong:true});assert.equal(r.finished,0);assert.equal(r.aborted,1)});
test('finish failure preserves durable row and reservations',async()=>{const r=await fixture(candidate,{finishError:true});assert.equal(r.finished,1);assert.equal(r.aborted,0);assert.equal(r.blocked,1);assert.equal(r.reserved,true)});
test('terminal step ACK failure preserves journal',async()=>{const r=await fixture(candidate,{liveTick:true,stepError:true});assert.equal(r.finished,0);assert.equal(r.aborted,0);assert.equal(r.blocked,1)});
test('normal nonterminal replay resumes',async()=>{const r=await fixture(candidate,{terminal:false});assert.equal(r.finished,0);assert.equal(r.aborted,0);assert.equal(r.hasTick,true)});
test('normal terminal tick settles',async()=>{const r=await fixture(candidate,{liveTick:true});assert.equal(r.finished,1);assert.equal(r.aborted,0);assert.equal(r.reserved,false)});
