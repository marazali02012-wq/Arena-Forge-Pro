const f=require('node:fs'),c=require('node:child_process'),a=require('node:assert/strict');
const raw=f.readFileSync(0), output={};
for(const n of ['m10','m34','m59']) {
  const v=c.spawnSync(process.execPath,['v328-final-runtime/'+n+'.cjs'],{input:raw,maxBuffer:8*1024*1024});
  a(v.status===0,n+' '+String(v.stderr));
  const r=JSON.parse(v.stdout);f.writeFileSync('v328-final-runtime/'+n+'.json',v.stdout);
  if(n==='m10'){a.equal(r.out.length,4);a(r.out.every(d=>d.rows[0].paintHash===d.rows[0].freshHash&&d.hitCount===2&&d.bakes===39));output[n]={firstFresh:r.out.length};}
  if(n==='m34'){a.equal(r.cases,48);a.equal(r.rows.filter(x=>x.hitMark.length).length,24);output[n]={cases:r.cases,hitMarks:24};}
  if(n==='m59'){a.equal(r.cases,420);a.equal(r.red,420);output[n]={cases:r.cases,oldFailures:r.red};}
}
console.log(JSON.stringify(output,null,2));
