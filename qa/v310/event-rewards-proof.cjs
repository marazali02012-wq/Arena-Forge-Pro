const a=require('node:assert/strict'),fs=require('node:fs');
const cases=[['event-baseline',5],['event-fixed-800',0],['event-fixed-740',0],['event-season-800',0]];
for(const [dir,expected] of cases){
 const {start,fault,afterReload,end,persisted,season,errs}=JSON.parse(fs.readFileSync(dir+'/trace.json'));
 a.equal(fault.tokens,expected);a.deepEqual(fault.claims,expected?['battle1']:[]);a.match(fault.toast,expected?/ödülü alındı/i:/ödülü kaydedilemedi/i);
 a.equal(afterReload.tokens,0);a.equal(end.badBuy.tokens,15);a.equal(end.badBuy.credits,start.credits);
 a.equal(end.claims.tokens,15);a.deepEqual(end.claims.claims,['battle1','win3']);a.equal(persisted.tokens,5);a.equal(persisted.credits-start.credits,150);a.deepEqual(errs,[]);
 if(dir==='event-season-800'){a.equal(season.failed.ok,false);a.equal(season.rolled,season.before);a.ok(season.res.every(x=>x.ok));a.equal(season.dup.ok,false);a.equal(season.credits,150);a.equal(season.shards,3);a.equal(season.seals,20);a.equal(season.passChests,1);}
 console.log(dir+': '+expected+' transient seals; settled 5 and +150 credits');
}
