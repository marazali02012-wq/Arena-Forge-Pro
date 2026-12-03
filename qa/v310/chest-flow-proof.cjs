const a=require('node:assert/strict'),fs=require('node:fs');
const tests=[['chest','small',1800000,75,1],['chest-battle','battle',7200000,175,2],['chest-epic','epic',21600000,350,3]];
for(const [path,tier,duration,credits,cards] of tests){
 const {empty,earned,started,early,persisted,preOpen,opened,reloaded,next,errs}=JSON.parse(fs.readFileSync(path+'/trace.json'));
 a.deepEqual(errs,[]);a.equal(empty.slots.filter(Boolean).length,0);a.ok(earned.every(e=>e.ok&&e.type===tier));
 a.equal(started.slots[0].readyAt-started.slots[0].startedAt,duration);a.equal(started.cfg[tier].cards,cards);
 a.equal(early.slots[1].startedAt,0);a.equal(early.credit,empty.credit);a.equal(early.packs,empty.packs);
 a.equal(persisted.slots[0].readyAt,started.slots[0].readyAt);a.equal(preOpen.credit,empty.credit);a.equal(opened.credit-preOpen.credit,credits);
 a.equal(opened.daily-empty.daily,1);a.equal(opened.packs-empty.packs,1);a.equal(opened.slots[0],null);
 a.equal(reloaded.credit,opened.credit);a.equal(reloaded.packs,opened.packs);a.equal(reloaded.slots[0],null);
 a.ok(next.slots[1].startedAt>0);a.equal(next.packs,opened.packs);
 console.log(JSON.stringify({tier,duration,credits,cards,reveal:opened.reveal}));
}
