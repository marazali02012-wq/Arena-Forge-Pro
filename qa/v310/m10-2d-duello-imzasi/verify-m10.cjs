'use strict';
const assert=require('assert/strict'),fs=require('node:fs');
const [old,next]=process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p)));
const sim=r=>{
 const base=r.trace.find(x=>x.fx.length)?.fx[0].id||0;
 return {label:r.label,init:r.init,errors:r.errors,trace:r.trace.map(({tau,tipForward,root,w,rx,fx,...x})=>({...x,fx:fx.map(({id,...f})=>({relativeId:id-base,...f}))}))};
};
assert.equal(old.length,15);assert.equal(next.length,15);
for(let i=0;i<old.length;i++)assert.deepEqual(sim(old[i]),sim(next[i]),old[i].label);
const records=next.map((r,j)=>{
 const hit=r.trace.find(x=>x.hits.length),tx=r.trace.at(-1),prior=old[j].trace;
 const pre=x=>x.filter(y=>(y.phase===1||y.phase===2)&&y.tau!==null&&y.tau>=0).length;
 return {scenario:r.label,ticks:r.trace.length,hits:tx.hits,markDuration:hit?.until?hit.until-hit.t:0,
  hp:tx.hp,earlyStrokeTicks:{before:pre(prior),after:pre(r.trace)},
  lunge:{baseTip:prior.find(x=>x.hits.length)?.tipForward??null,tip:hit?.tipForward??null,root:hit?.root??null},
  reactions:tx.hits.map(h=>r.trace.find(x=>x.t===h.t).rx[h.uid-91]?.name||null)};
});
assert.ok(records.filter(r=>r.scenario.endsWith('-normal')).every(x=>x.earlyStrokeTicks.before>0&&x.earlyStrokeTicks.after===0));
console.log(JSON.stringify({pairs:15,parity:true,ticksPerSide:records.reduce((n,r)=>n+r.ticks,0),records},null,2));
