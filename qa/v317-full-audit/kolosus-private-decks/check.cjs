'use strict';
const assert=require('node:assert/strict'),{makeSeatDecks}=require(process.env.QA_OLD||'./decks.cjs');
assert.equal(typeof makeSeatDecks,'function','shared card ID must resolve inside each seat deck');
const cards=Array.from({length:12},(_,i)=>({id:i+1,type:'kind'+i,slotIndex:i%2}));
const plans=makeSeatDecks(cards,[3,6,9,12],[2,4,6,8,10]);
assert.deepEqual(plans.map(p=>p.cards[1].type),['kind2','kind5','kind8','kind11']);
for(const p of plans){
 assert.equal(Object.keys(p.cards).length,12);
 assert.equal(new Set([...p.hand,...p.queue]).size,12);
 assert.equal(p.hand.length,5);assert.equal(p.hand[0],1);
 assert.deepEqual(Object.values(p.cards).map(x=>x.type).sort(),cards.map(x=>x.type).sort());
}
plans[0].cards[1].type='changed';
assert.equal(plans[1].cards[1].type,'kind5');assert.equal(cards[2].type,'kind2');
assert.throws(()=>makeSeatDecks(cards,[1,1,1,1],[2,3,4,5,6]));
console.log('PASS same slot ID resolves four separate types; native deck multiset and size retained');
