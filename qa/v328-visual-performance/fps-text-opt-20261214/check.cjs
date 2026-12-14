'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const [before,after]=process.argv.slice(2).map(p=>fs.readFileSync(p));
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
assert.equal(sha(before),'8102bc2b2ae76a218028b8ca0b4b07193c0f8f62eb0b6849bbd0536cec761c77');
assert.equal(sha(after),'26f00f9ae2f724be2ab19b8df27ed3de324e8d6a48a4d035bf8459ad4561e9aa');
function extract(b,s){const i=b.indexOf(s),j=b.indexOf('\n}',i);assert(i>=0&&j>i&&b.lastIndexOf(s)===i);return b.subarray(i,j+2).toString();}
const old=extract(before,'function af310UpperDamageSlot('),neu=extract(after,'function af310UpperDamageSlot(');
for(const s of ['function drawCombatTexts(dt){','function tick(ts){','function draw(dt=1/60){','function af321PerfSample(ms){','function af328StepFallen(dt,paint){'])assert.equal(extract(before,s),extract(after,s));
function fixture(src){return new Function(`let W=800,H=360,af310UpperSlots=new WeakMap(),afV320CaptionRects=[],metrics=0;const ctx={measureText:t=>{metrics++;return {width:t.length*7.2}}};\n${src}\nreturn {size:(w,h)=>{W=w;H=h;},place:af310UpperDamageSlot,read:t=>af310UpperSlots.get(t),metrics:()=>metrics};`)();}
function rng(seed){return ()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);}
function instrument(arr,counter){Object.defineProperty(arr,'every',{value:function(fn,that){counter.calls++;return Array.prototype.every.call(this,(...a)=>{counter.predicates++;return fn.apply(that,a);});}});return arr;}
const tally={old:{calls:0,predicates:0},new:{calls:0,predicates:0}};
let cases=0,placed=0,hidden=0;const byDensity={};
for(const w of [640,740,800,1280])for(const height of [320,360,720])for(const n of [1,8,24,48])for(let seed=1;seed<=5;seed++){
 const x=fixture(old),y=fixture(neu),r=rng(seed*313+w*17+height+n);const labels=Array.from({length:n},(_,i)=>({text:String((i+1)*177),x:r()*w,y:r()*height*.8}));
 const local={old:{calls:0,predicates:0},new:{calls:0,predicates:0}};
 for(let frame=0;frame<6;frame++){
  const W=frame===3?w+40:w,H=height; x.size(W,H);y.size(W,H);
  const rects=Array.from({length:n*2},(_,i)=>{const l=r()*W,t=H*(.14+.49*r());return {l,r:l+12+r()*65,t,b:t+8+r()*20}});
  const u1=instrument([],local.old),u2=instrument([],local.new),o1=instrument(rects.slice(),local.old),o2=instrument(rects.slice(),local.new);
  for(const t of labels){const size=[11,12,14,17][Math.floor(r()*4)],base={x:t.x+(r()-.5)*20,y:t.y-frame*2+(r()-.5)*6};const a=x.place(t,base,u1,size,o1),b=y.place(t,base,u2,size,o2);assert.deepEqual(b,a);assert.deepEqual(y.read(t),x.read(t));assert.deepEqual(u2,u1);cases++;if(a)placed++;else hidden++;}
 }
 assert.equal(x.metrics(),y.metrics());assert(local.new.calls<=local.old.calls&&local.new.predicates<=local.old.predicates);
 for(const k of ['old','new'])for(const f of ['calls','predicates'])tally[k][f]+=local[k][f];
 const d=byDensity[n]??={old:0,new:0};d.old+=local.old.predicates;d.new+=local.new.predicates;
}
assert(tally.new.predicates<tally.old.predicates);
console.log(JSON.stringify({cases,placed,hidden,tally,byDensity,scope:'actual placement functions; synthetic obstacles and label sequences; mock metrics; no browser/device FPS'},null,2));
