const fs=require('node:fs');
const vm=require('node:vm');
const assert=require('node:assert/strict');
const raw=fs.readFileSync(process.argv[2], 'utf8');
function extract(name){
 const start=raw.indexOf('function '+name+'(){');
 assert(start>=0,name);
 const end=raw.indexOf('\n}',start);
 assert(end>start,name);
 return raw.slice(start,end+2);
}
const src=['resolveMatchTimeout','af327TimeoutWouldDraw','af327TimeUp'].map(extract).join('\n');
function sample(a,e,maxA,maxE,t,late=false){
 const result=[];
 const sandbox={Math,playing:true,allySharedHP:a,enemySharedHP:e,allyTowerMax:maxA,TOWER_MAX_HP:maxE,allyTowerHP:[a,a,a],enemyHP:[e,e,e],AF_PORTAL_HP_FACTOR:[1,1,1],MATCH_DURATION:180,AF327_OT:30,af327OTOn:late,elapsed:t,matchStats:{},showNotice(){},af274Beep(){},drawBackground(){},endGame(out,desc){result.push({out,desc})}};
 vm.runInNewContext(src+'\nif(af327TimeUp())resolveMatchTimeout();',sandbox);
 return {result,overtime:sandbox.af327OTOn};
}
assert.equal(sample(30000,10000,39819,39819,180).result[0].out,true);
assert.equal(sample(10000,30000,39819,39819,180).result[0].out,false);
assert.deepEqual(sample(20000,10000,40000,20000,180),{result:[],overtime:true});
assert.equal(sample(39819,39819,39819,39819,210,true).result[0].out,null);
assert.equal(sample(39819,39819,39819,39819,210,true).overtime,true);
console.log('5 existing timing and HP outcome checks, no timing procedure changed.');
