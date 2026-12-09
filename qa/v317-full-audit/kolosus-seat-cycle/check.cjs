'use strict';
const assert=require('node:assert/strict'),{advanceResources}=require(process.env.QA_LEGACY||'./clock.cjs');
assert.equal(typeof advanceResources,'function','spent seats need independent draw and refill');
const draw=s=>{s.hand.push(s.queue.shift());s.cap++;}; // arithmetic test; browser uses actual V317 drawBattleCard.
const s={energy:0,cap:2,nextEnergy:1.7,clock:0,hand:[1,2,3,4],queue:[5],draws:[4]};
assert.equal(advanceResources(s,3.99,1.7,draw),true);
assert.equal(s.energy,2);assert.equal(s.hand.length,4);
assert.equal(advanceResources(s,4,1.7,draw),true);
assert.deepEqual(s.hand,[1,2,3,4,5]);assert.equal(s.cap,3);
assert.equal(advanceResources(s,4,1.7,draw),true);assert.equal(s.hand.length,5);
assert.equal(advanceResources(s,5.11,1.7,draw),true);assert.equal(s.energy,3);
assert.equal(advanceResources(s,1,1.7,draw),false);assert.equal(s.clock,5.11);
console.log('PASS independent elapsed clock, one due draw, cap and refill');
