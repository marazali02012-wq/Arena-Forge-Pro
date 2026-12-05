'use strict';
const assert=require('assert/strict'),fs=require('node:fs');
const [old,next]=process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p)));
const sim=r=>{
 const base=r.trace.find(x=>x.fx.length)?.fx[0].id||0;
 return {label:r.label,init:r.init,errors:r.errors,trace:r.trace.map(({tau,tipForward,staffTop,root,w,rx,fx,...x})=>({...x,fx:fx.map(({id,...f})=>({relativeId:id-base,...f}))}))};
};
assert.equal(old.length,15);assert.equal(next.length,15);
for(let i=0;i<old.length;i++)assert.deepEqual(sim(old[i]),sim(next[i]),old[i].label);
const records=next.map((r,j)=>{
 const hit=r.trace.find(x=>x.hits.some(h=>h.source===11)),tx=r.trace.at(-1),prior=old[j].trace;
 const pre=x=>x.filter(y=>(y.phase===1||y.phase===2)&&y.tau!==null&&y.tau>=0).length;
 return {scenario:r.label,ticks:r.trace.length,hits:tx.hits,delay:tx.delay,hp:tx.hp,guard:r.trace.find(x=>x.phase===1)?.dr??0,
  earlyStrokeTicks:{before:pre(prior),after:pre(r.trace)},
  staff:{baseTip:prior.find(x=>x.hits.some(h=>h.source===11))?.tipForward??null,tip:hit?.tipForward??null,root:hit?.root??null},
  reaction:hit?.rx[1]?.name??null};
});
const norms=records.filter(r=>r.scenario.endsWith('-normal'));
assert.ok(norms.every(x=>x.earlyStrokeTicks.before>0&&x.earlyStrokeTicks.after===0));
for(const team of ['ally','enemy']){
 const n=records.find(r=>r.scenario==='740-1-'+team+'-normal').hits.find(h=>h.uid===11);
 const c=records.find(r=>r.scenario==='740-1-'+team+'-no-skill').hits.find(h=>h.uid===11);
 assert.ok(n.amount<c.amount&&Math.abs(n.amount-c.amount*.6)<1.1);
}
console.log(JSON.stringify({pairs:15,parity:true,ticksPerSide:records.reduce((n,r)=>n+r.ticks,0),records},null,2));
