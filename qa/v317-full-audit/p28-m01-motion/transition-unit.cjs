'use strict';
// Probe the exact extracted AF321 function without a game/browser. Not a visual acceptance gate.
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),crypto=require('node:crypto');
const inputs=process.argv.slice(2);
assert.equal(inputs.length,2);
const [baseline,v2]=inputs.map(f=>fs.readFileSync(f,'utf8'));
const hash=s=>crypto.createHash('sha256').update(s).digest('hex');
assert.equal(hash(baseline),'d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b');
assert.equal(hash(v2),'efd46f6bfe8f363057e465a830e6a69a7f77f7a2515385c8dc7b84c7d0061d37');
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),lerp=(a,b,t)=>a+(b-a)*t;
const sstep=(a,b,x)=>{let q=clamp((x-a)/(b-a),0,1);return q*q*(3-2*q);};
function kernel(s) {
 const a='function afM01Plant(', b='\nfunction pose(K,st,env){';
 assert.equal(s.split(a).length,2); return vm.runInNewContext('('+a+s.split(a)[1].split(b)[0]+')',{clamp,lerp,sstep});
}
const tests=[];
for(const sx of [-.23547,.23547]) for(const verticalShift of [-5.3,-1.8,0,1.8,5.3]) {
 const run=fn=>{
  const K={Hs:125,rig:{f:1,fL:[0,120],fR:[8,120]},anchor:[0,130],footSole:{g:128,o:[0,0]}};
  const st={p:.438,sf:.575,wW:1},env={m01Contact:{sx,k:Math.abs(sx),X:0,Y:5.3}};
  function step(q,Y,swingLift){
   st.p=q;env.m01Contact.Y=Y;
   const feet=[[0,8-swingLift],[0,8-swingLift]];
   fn(K,st,env,feet);
   return Y+(feet[0][1]-10)*Math.abs(sx);
  }
  const first=step(.438,5.3,0);
  const hold=step(.560,5.3+verticalShift,0);
  const lift=step(.655,5.3+verticalShift,7);
  const settle=step(.765,5.3+verticalShift,9);
  assert([first,hold,lift,settle].every(Number.isFinite));
  return {first,hold,lift,settle};
 };
 const a=run(kernel(baseline)),b=run(kernel(v2));
 assert(Math.abs(b.first-b.hold)<1e-8);
 assert.equal(a.settle,b.settle);
 // No absolute guarantee that every offset direction improves toe-off: positive offsets can cancel the foot lift.
 if(verticalShift!==0) assert(Math.abs(a.first-a.hold)>Math.abs(b.first-b.hold));
 tests.push({sx,verticalShift,baseline:a,candidate:b});
}
console.log(JSON.stringify({scope:'exact function isolated; render gait and physical measurement not covered',tests},null,2));
