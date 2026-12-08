const fs=require('node:fs');
const vm=require('node:vm');
const assert=require('node:assert/strict');
const raw=fs.readFileSync(process.argv[2], 'utf8');
const m=raw.match(/    elapsed=clamp\(snapshot\.elapsed,0,1800,elapsed\);[\s\S]*?if\(seq\)ctx\.lastAppliedSnapshot=seq;/);
assert(m);
const src=m[0];
function step({mode='arena',ot=30,time,prior=false,final=false}){
  const box={elapsed:0,af327OTOn:prior,ctx:{modeId:mode},snapshot:{elapsed:time,final:final?{}:null},seq:9,MATCH_DURATION:180,AF327_OT:ot,clamp:(x,a,b)=>Math.min(b,Math.max(a,x))};
  vm.runInNewContext(src,box);
  assert.equal(box.ctx.lastAppliedSnapshot,9);
  return box.af327OTOn;
}
assert.equal(step({time:179.99}),false);
assert.equal(step({time:180}),false);
assert.equal(step({time:181.2}),true);
assert.equal(step({time:181.2,final:true}),false);
assert.equal(step({time:210,prior:true,final:true}),true);
assert.equal(step({time:181.2,mode:'flag'}),false);
assert.equal(step({time:181.2,ot:0}),false);
console.log('7/7 Arena clock checks');
