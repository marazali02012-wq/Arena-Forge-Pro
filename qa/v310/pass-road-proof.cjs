const a=require('node:assert/strict'),fs=require('node:fs');
for(const [basis,candidate] of [['pass-base-800','pass-toast-800'],['pass-base-740','pass-toast-740']]){
 const b=JSON.parse(fs.readFileSync(basis+'/trace.json')),c=JSON.parse(fs.readFileSync(candidate+'/trace.json'));
 const {reminderVisibility,claimVisible,connectivityVisibility,shadow,...mech}=c;
 const {reminderVisibility:old,claimVisible:oldClaim,connectivityVisibility:oldK,shadow:oldArt,...mechB}=b;
 function summary(t){return {xp:t.passAfter.pass.xp,credits:t.reloaded.credits,passFree:t.reloaded.pass.claimedFree,passPremium:t.reloaded.pass.claimedPremium,road:t.reloaded.claimed,shards:t.reloaded.shards,errs:t.errs,trophies:t.reloaded.cups}}
 a.deepEqual(summary(mechB),summary(mech));
 a.equal(old,'visible');a.equal(reminderVisibility,'hidden');a.ok(oldClaim&&claimVisible);
 a.equal(oldK,'visible');a.equal(connectivityVisibility,'visible');
 a.deepEqual(shadow,oldArt);
 a.ok(shadow&&!shadow.placeholder&&shadow.width>=128&&shadow.height>=128);
 console.log(JSON.stringify({candidate,reminderVisibility,claimVisible,connectivityVisibility,oldArt,shadow,result:summary(mech)}));
}
