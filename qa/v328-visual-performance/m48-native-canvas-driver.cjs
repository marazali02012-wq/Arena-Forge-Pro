'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),path=require('node:path');
const recipePath=path.join(__dirname,'m48-false-execution-color.cjs');
const mod={exports:{}};
vm.runInNewContext(fs.readFileSync(recipePath,'utf8').replace('module.exports={patch,test};','module.exports={patch,test,cases};'),{require,module:mod});
const {patch,test,cases}=mod.exports;
const base=fs.readFileSync(process.argv[2],'utf8'),out=patch(base),report=test(base,out);
const bounds=s=>{
 const x="AF285_VFX.shadow_dash=function(f,p){\n  if(f.card==='afn_alize_bicakli'";
 const i=s.indexOf(x),j=s.indexOf('\n};',i);
 a(i>=0&&j>i&&s.indexOf(x,i+1)<0);return s.slice(i,j+3);
};
const draw=bounds(base);a.equal(bounds(out),draw,'renderer unexpectedly edited');
const rows=s=>cases(s).map(({mode,team,lane,flag,strokes,mechanics})=>({mode,team,lane,flag,strokes,...mechanics.dash}));
console.log(JSON.stringify({report,draw,before:rows(base),after:rows(out)}));
