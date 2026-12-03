const a=require('node:assert/strict'),fs=require('node:fs');
for(const dir of ['minion-fragments-up','minion-fragments-740']){
 const {fixture,before,after,reloaded,r,up,errs}=JSON.parse(fs.readFileSync(dir+'/trace.json'));
 const t=fixture.choice.unit;a.equal(t,'af37_kilicli_asker');a.equal(fixture.choice.amount,2);
 a.ok(r.claim.ok);a.equal(r.duplicate.ok,false);a.deepEqual(Object.keys(after.shards).filter(k=>(after.shards[k]||0)!==(before.shards[k]||0)),[t]);
 a.equal(after.shards[t]-before.shards[t],2);a.deepEqual(up.start,up.afterGate);a.equal(up.blocked,false);a.equal(up.blockedAfter,up.blockedBefore);
 a.ok(up.steps.every(x=>x.ok));a.equal(up.steps.at(-1).pu,5);a.deepEqual(up.short,up.afterReject);a.equal(up.req,3);a.equal(up.finish.level,2);a.equal(up.finish.pieces,0);a.equal(up.ready.credits-up.finish.credits,50);a.equal(up.finish.credits,reloaded.credits);a.deepEqual(reloaded.pass.claimedFree,[3]);a.deepEqual(errs,[]);
 console.log(dir+': targeted +2, five power steps, shortfall and premium guards, level 2 and saved settlement.');
}
