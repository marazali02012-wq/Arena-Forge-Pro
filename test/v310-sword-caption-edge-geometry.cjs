'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const [base,old,candidate]=process.argv.slice(2);
function extract(file){const s=fs.readFileSync(file,'utf8'),a=s.indexOf('AF285_VFX.label=function(f,p){'),b=s.indexOf('\n};',a);assert(a>=0&&b>a);return s.slice(a,b+3);}
function getX(src,W,half,pos,card,team){
 // Execute the actual x-placement statements, without replacing their expressions.
 const lines=src.slice(src.indexOf('  const x=Math.max('));
 const oldStart=src.indexOf('  const labelX='),newStart=src.indexOf('  let labelX=');
 const start=newStart>=0?newStart:oldStart>=0?oldStart:src.indexOf('  const x=Math.max(');
 const end=src.indexOf(';',src.indexOf('  const x=Math.max('))+1;
 assert(start>=0&&end>start);
 return vm.runInNewContext('(()=>{'+src.slice(start,end)+';return x})()', {W,half,pos,f:{card,team},Math});
}
const [baseSource,oldSource,candidateSource]=[base,old,candidate].map(extract);
let count=0,improved=0;
for(const W of [740,800])for(const half of [20,35,60])for(const px of [16,32,64])for(const team of ['ally','enemy'])for(const x of [0,half,half+1,W/2,W-half-1,W-half,W]){
 const pos={x,px},id='af37_kilicli_asker',other='af37_agir_zirhli';
 const original=getX(baseSource,W,half,pos,id,team),v1=getX(oldSource,W,half,pos,id,team),v2=getX(candidateSource,W,half,pos,id,team);
 assert(v2>=half&&v2<=W-half);
 assert(Math.abs(v2-original)>=Math.abs(v1-original)-1e-9);
 assert(Math.abs(v2-original)>0);
 assert.equal(getX(candidateSource,W,half,pos,other,team),getX(baseSource,W,half,pos,other,team));
 if(Math.abs(v2-original)>Math.abs(v1-original)+1e-9)improved++;
 count++;
}
console.log(JSON.stringify({checks:count,improved,scope:'actual source placement statements; not full battle visual proof'}));
