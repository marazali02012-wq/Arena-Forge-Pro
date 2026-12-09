'use strict';
const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs');
const ctx=vm.createContext({});
vm.runInContext(fs.readFileSync(process.env.QA_BRIDGE||'four.js','utf8'),ctx);
assert.equal(typeof ctx.createFourEngineProbe,'function','four queued seats do not have private hands and energy');
let active={energy:2, hand:[1,2], disc:[], queue:[], draws:[]}; const original=active;
const probe=ctx.createFourEngineProbe({
 read:()=>active,write:x=>{active=x;},
 send:cmd=>{if(!active.hand.includes(cmd.cardId))return {ok:false,code:'no_card'};if(active.energy<2)return {ok:false,code:'energy'};active.hand.splice(active.hand.indexOf(cmd.cardId),1);active.energy-=2;return {ok:true,cost:2};}
},original);
const card=(seat,order=seat,seq=1,cardId=1)=>({seat,team:seat%2?'A':'B',order,seq,cardId,lane:1,x:.39});
assert.equal(probe.apply(card(1)).result.ok,true);
assert.equal(probe.read(1).energy,0);
assert.equal(probe.read(2).energy,2);
assert.equal(probe.apply(card(1)).duplicate,true);
assert.equal(probe.apply(card(2)).result.ok,true);
assert.equal(probe.apply(card(3)).result.ok,true);
assert.equal(probe.apply(card(4)).result.ok,true);
assert.equal(probe.apply(card(2,5,2,2)).result.code,'energy');
assert.equal(probe.apply(card(1,6,2,1)).result.code,'no_card');
assert.equal(probe.apply({...card(2,7,3,2),team:'A'}).code,'wrong_seat');
assert.equal(active,original);assert.deepEqual(original.hand,[1,2]);
assert.equal(probe.read(2).hand.join(','),'2');
console.log('PASS four separate hands and energy; shared adapter; duplicate and rejection no second spend');
