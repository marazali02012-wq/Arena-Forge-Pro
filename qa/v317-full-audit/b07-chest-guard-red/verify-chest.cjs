const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const html=fs.readFileSync(process.argv[2],'utf8');
const match=html.match(/function updateChestUI\(\)\{[\s\S]+?\n\}\nfunction afStartChestSlot/);
assert(match);
const fn=match[0].slice(0,match[0].lastIndexOf('\nfunction afStartChestSlot'));
const writes={};
const node=id=>{let value=''; return { get textContent(){return value},set textContent(x){writes[id]=(writes[id]||0)+1;value=x;},style:{}}};
const els=Object.fromEntries(['cardDropOdds','chestSlotCount','chestStatus','chestProgressFill'].map(id=>[id,node(id)]));
let slots=[null,null,null,null], now=1000, timer=-1, ticks=0;
const ctx={profile:{},document:{getElementById:id=>els[id]},$:id=>els[id],afBattleChestSlots:()=>slots,
 trustedNow:()=>now,afBattleChestTimerIndex:()=>timer,CHEST_SLOT_COUNT:4,
 CHEST_TYPES:{wood:{name:'Tahta',duration:1000}},formatRemaining:n=>n+' ms',AF324:{tick:()=>ticks++}};
vm.runInNewContext(fn+'\nthis.run=updateChestUI',ctx);
const read=()=>Object.fromEntries(Object.entries(els).slice(0,3).map(([k,v])=>[k,v.textContent]));
ctx.run();const empty=read();assert.match(empty.chestStatus,/4 yuva boş/);
ctx.run();assert.deepEqual(read(),empty);
slots=[{type:'wood',startedAt:0},null,null,null];ctx.run();assert.match(els.chestStatus.textContent,/bekliyor/);
slots[0]={type:'wood',startedAt:1000,readyAt:2000};timer=0;now=1250;ctx.run();
assert.match(els.chestStatus.textContent,/750 ms/);assert.equal(els.chestProgressFill.style.width,'25%');
ctx.run();now=1500;ctx.run();assert.match(els.chestStatus.textContent,/500 ms/);
now=2000;ctx.run();assert.match(els.chestStatus.textContent,/hazır/);assert.equal(els.chestProgressFill.style.width,'100%');
ctx.run();assert.equal(ticks,8);
assert.deepEqual(writes,{cardDropOdds:1,chestSlotCount:2,chestStatus:5});
console.log('8 ticks; same-value text writes suppressed; timer, ready and tick preserved');
