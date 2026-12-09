'use strict';
const assert=require('node:assert/strict');
function eligible(attacker,target,legacyQueenExtension,sharedBoss){
 return attacker.lane===target.lane||(legacyQueenExtension&&target!==sharedBoss);
}
const boss={lane:1},queen={lane:1};
const legacy=process.env.QA_OLD?((u,v,old)=>u.lane===v.lane||old):eligible;
assert.equal(legacy({lane:0,team:'A'},boss,true,boss),false,'only A could use inherited cross-lane Queen exception');
assert.equal(legacy({lane:2,team:'B'},boss,false,boss),false);
assert.equal(legacy({lane:1,team:'A'},boss,true,boss),true);
assert.equal(legacy({lane:0,team:'A'},queen,true,boss),true);
console.log('PASS shared boss same-lane targeting, Queen-specific exception kept');
