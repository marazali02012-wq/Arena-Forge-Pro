/* Deterministic ownership checks for the exact game cache, with controlled decode resolution. */
const {readFileSync}=require('node:fs');
const assert=require('node:assert/strict');
const vm=require('node:vm');
const html=readFileSync(process.argv[2],'utf8');
const a=html.indexOf(' const hdTypes = new Map()'),b=html.indexOf('\n function ready(img) {',a);
assert(a>0&&b>a);
const script=html.slice(a,b)+'\n globalThis.unit={hdUse, state:()=>[hdImgsLive.size,hdTypes.size,hdCell], release:typeof hdRelease==="function"?hdRelease:()=>{}};';
let time=0;const jobs=[];const sandbox={window:{},performance:{now:()=>time},
  createImageBitmap(img,opts){return new Promise((resolve,reject)=>jobs.push({resolve,reject,img,opts}));}};
vm.runInNewContext(script,sandbox);
const {hdUse,state,release}=sandbox.unit;
const bm=()=>({closed:0,close(){this.closed++;}});
const flush=()=>new Promise(r=>setImmediate(r));
(async()=>{
 // Close a completed menu bitmap. Source and requested visual dimensions remain intact.
 const first={src:"first"}; hdUse(first,"A"); const j=jobs.shift(),x=bm();
 assert.equal(j.opts.resizeWidth,1024);assert.equal(j.opts.resizeHeight,512);j.resolve(x);await flush();
 assert.equal(hdUse(first,"A"),x); release();
 assert.equal(x.closed,1,'completed HD strip not closed when leaving battle');
 assert.equal(first.src,'first'); assert.deepEqual(Array.from(state()),[0,0,0]);
 release();assert.equal(x.closed,1,'double release');
 // Old promise resolves after a new request using the very same cell size and image.
 hdUse(first,"A");const old=jobs.shift();
 release(); hdUse(first,"A");const fresh=jobs.shift();
 assert.deepEqual(old.opts,fresh.opts);
 const src=bm(); old.resolve(src); await flush();
 assert.equal(src.closed,1,'stale same-size result was not discarded');
 assert.equal(first._afBm,null,'obsolete bitmap was installed');
 const newImg=bm();fresh.resolve(newImg);await flush();
 assert.equal(hdUse(first,"A"),newImg);assert.equal(newImg.closed,0);
 // A stale decode exception cannot reset a newer job and cause duplicate decode.
 release();hdUse(first,"A");const rejection=jobs.shift();
 release();hdUse(first,"A");const ok=jobs.shift();
 rejection.reject(Error('old failure'));await flush();
 hdUse(first,"A");assert.equal(jobs.length,0,'an old rejection reopened a decode');
 const kept=bm();ok.resolve(kept);await flush();
 assert.equal(hdUse(first,"A"),kept);
 // Legacy quiet timeout still releases entries after 20s without lowering quality arbitrarily.
 time=22000;const next={src:"second"};hdUse(next,"B");
 assert.equal(kept.closed,1);assert.equal(first._afBm,null);
 const nk=bm();jobs.shift().resolve(nk);await flush();release();assert.equal(nk.closed,1);
 console.log('PASS: close/idempotence, same-size race, stale rejection, quiet expiry; 1024×512 unchanged');
})().catch(e=>{console.error(e);process.exitCode=1;});
