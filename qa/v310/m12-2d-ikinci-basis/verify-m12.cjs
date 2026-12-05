'use strict';
const assert=require('assert/strict'),fs=require('node:fs');
const [old,next]=process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p)));
const sim=r=>{
 const base=r.trace.find(x=>x.fx.length)?.fx[0].id||0;
 return {label:r.label,init:r.init,errors:r.errors,trace:r.trace.map(({tau,tipForward,root,w,secondPose,rx,fx,...x})=>({...x,fx:fx.map(({id,...f})=>({relativeId:id-base,...f}))}))};
};
assert.equal(old.length,15);assert.equal(next.length,15);
for(let i=0;i<old.length;i++)assert.deepEqual(sim(old[i]),sim(next[i]),old[i].label);
const records=next.map((r,j)=>{
 const first=r.trace.find(x=>x.hits.length),second=r.trace.find(x=>x.hits.length===2),tx=r.trace.at(-1),prior=old[j].trace;
 return {scenario:r.label,ticks:r.trace.length,hits:tx.hits,hp:tx.hp,
  intervals:second&&first?second.t-first.t:null,
  firstPose:{before:prior.find(x=>x.hits.length)?.tau??null,after:first?.tau??null,reach:first?.tipForward??null,root:first?.root??null},
  secondPose:{before:prior.find(x=>x.hits.length===2)?.tau??null,after:second?.tau??null,reach:second?.tipForward??null,root:second?.root??null},
  reactions:tx.hits.map(h=>r.trace.find(x=>x.t===h.t).rx[h.uid-91]?.name||null)};
});
assert.ok(records.filter(r=>r.scenario.endsWith('-normal')).every(x=>x.firstPose.before>0&&x.secondPose.before>0&&x.firstPose.after===0&&x.secondPose.after===0));
console.log(JSON.stringify({pairs:15,parity:true,ticksPerSide:records.reduce((n,r)=>n+r.ticks,0),records},null,2));
