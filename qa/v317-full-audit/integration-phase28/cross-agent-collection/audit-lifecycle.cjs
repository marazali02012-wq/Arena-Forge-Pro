'use strict';
// RC1.2 diagnostics only; no gameplay or rendering changes.
const fs=require('node:fs'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const base='40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e';
const hash=s=>crypto.createHash('sha256').update(s).digest('hex');
const edits=[
 ['const AFP296_AUDIT={next:0,seen:new Set(),stuck:new WeakMap(),deadSince:new WeakMap()};','const AFP296_AUDIT={next:0,seen:new WeakMap(),stuck:new WeakMap(),deadSince:new WeakMap()};'],
 ["  const key=(u.uid||0)+':'+reason;if(AFP296_AUDIT.seen.has(key))return;AFP296_AUDIT.seen.add(key);","  let reasons=AFP296_AUDIT.seen.get(u);if(!reasons){reasons=new Set();AFP296_AUDIT.seen.set(u,reasons);}\n  if(reasons.has(reason))return;reasons.add(reason);"],
 ["function af330StartMatch(){\n const seed=af330NewSeed();af330SeedRng(seed);","function af330StartMatch(){\n AFP296_AUDIT.next=0;AFP296_AUDIT.seen=new WeakMap();AFP296_AUDIT.stuck=new WeakMap();AFP296_AUDIT.deadSince=new WeakMap();\n const seed=af330NewSeed();af330SeedRng(seed);"]
];
function transform(s,reverse=false){if(!reverse)assert.equal(hash(s),base);for(const [a,b] of edits){const [from,to]=reverse?[b,a]:[a,b];assert.equal(s.split(from).length,2,'unique anchor');s=s.replace(from,()=>to);}if(reverse)assert.equal(hash(s),base);return s;}
module.exports={transform,hash,base};
if(require.main===module){const [mode,input,output]=process.argv.slice(2);assert.ok(['apply','reverse'].includes(mode));fs.writeFileSync(output,transform(fs.readFileSync(input,'utf8'),mode==='reverse'),{flag:'wx',mode:0o600});}
