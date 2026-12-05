'use strict';
const assert=require('assert/strict'),fs=require('node:fs');
const [old,next]=process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p)));
const sim=r=>{
 const base=r.trace.find(x=>x.fx.length)?.fx[0].id||0;
 return {label:r.label,init:r.init,errors:r.errors,trace:r.trace.map(({tau,tipRelY,w,rx,fx,...x})=>({...x,fx:fx.map(({id,...f})=>({relativeId:id-base,...f}))}))};
};
assert.equal(old.length,15);assert.equal(next.length,15);
for(let i=0;i<old.length;i++)assert.deepEqual(sim(old[i]),sim(next[i]),old[i].label);
const records=next.map((r,j)=>{
 const hit=r.trace.find(x=>x.hits.length),tx=r.trace.at(-1),prior=old[j].trace;
 const top=x=>Math.min(...x.filter(y=>y.phase===1&&y.tipRelY!==null).map(y=>y.tipRelY));
 const pre=x=>x.filter(y=>(y.phase===1||y.phase===2)&&y.tau!==null&&y.tau>=0).length;
 return {scenario:r.label,ticks:r.trace.length,hits:tx.hits,stuns:tx.stuns,hitReactions:hit?.rx.map(x=>x?.name||null)??[],hp:tx.hp,
   earlyDownstrokeTicks:{before:pre(prior),after:pre(r.trace)},
   weaponTip:{impactBefore:prior.find(x=>x.hits.length)?.tipRelY??null,impactAfter:hit?.tipRelY??null,windBefore:Number.isFinite(top(prior))?top(prior):null,windAfter:Number.isFinite(top(r.trace))?top(r.trace):null}};
});
assert.ok(records.filter(r=>r.scenario.endsWith('-normal')).every(x=>x.earlyDownstrokeTicks.before>0&&x.earlyDownstrokeTicks.after===0&&x.weaponTip.windAfter<x.weaponTip.windBefore-.35));
console.log(JSON.stringify({pairs:15,parity:true,ticksPerSide:records.reduce((n,r)=>n+r.ticks,0),records},null,2));
