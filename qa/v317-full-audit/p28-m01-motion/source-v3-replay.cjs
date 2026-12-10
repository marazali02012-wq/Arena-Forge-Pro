'use strict';
const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const [html,...logs]=process.argv.slice(2);
const src=fs.readFileSync(html,'utf8');
assert.equal(crypto.createHash('sha256').update(src).digest('hex'),'1347c016f28520b7bf8cb04e5c398020544728da2fbe8b6ef35d479ce1a9c436');
const s=src.indexOf('function afM01DepthStep('),e=src.indexOf('\nfunction pose(',s);
const step=vm.runInNewContext('('+src.slice(s,e)+')',{clamp:(x,a,b)=>Math.max(a,Math.min(x,b))});
const runs=[];
for(const log of logs)for(const c of JSON.parse(fs.readFileSync(log,'utf8')).cases){
 const states=c.trace[0].actors.map(()=>({}));let last=null,maxCorrection=0,rawPeak={stance:0,toe:0,swing:0},fixedPeak={...rawPeak};
 for(const row of c.trace){
  for(let i=0;i<row.actors.length;i++){
   const a=row.actors[i],p=a.pose,st=states[i],old=last?.actors[i],b=old?.pose,prev=st.fixed;
   if(!p||!a.live){st.m01Depth=null;st.fixed=null;continue;}
   st.p=p.phase;st.sf=p.stance;st.wW=p.weight;st.tau=p.tau;st.m01Plant=p.held?{feet:p.held}:null;
   const f=p.feet.map(pt=>pt.slice());
   step({rig:{fL:[0,0],fR:[0,0]},anchor:[0,0]},st,{dt:last?row.t-last.t:0,m01Contact:{Y:0,k:1,sx:Math.sign(p.scale),px:a.vis.px}},f,old?.x!==a.x);
   st.fixed=f;
   for(let j=0;j<2;j++){
    assert.equal(f[j][0],p.feet[j][0]);
    maxCorrection=Math.max(maxCorrection,Math.abs(f[j][1]-p.feet[j][1]));
    if(!b||!old?.live||!prev||old.x===a.x||p.tau!==null||b.tau!==null||Math.min(b.weight,p.weight)<.98)continue;
    const q=(b.phase+.5*j)%1,r=(p.phase+.5*j)%1;
    const k=q<=r&&r<b.stance?'stance':q<b.stance&&r>=b.stance?'toe':q<=r&&q>=b.stance?'swing':null;
    if(k){
     rawPeak[k]=Math.max(rawPeak[k],Math.hypot(...p.feet[j].map((x,d)=>x-b.feet[j][d])));
     fixedPeak[k]=Math.max(fixedPeak[k],Math.hypot(...f[j].map((x,d)=>x-prev[j][d])));
    }
   }
  }
  last=row;
 }
 assert(fixedPeak.stance<=Math.min(.95,rawPeak.stance+.02));
 assert(fixedPeak.toe<=rawPeak.toe+.20&&fixedPeak.swing<=rawPeak.swing+.20);
 runs.push({label:c.label,rawPeak,fixedPeak,maxCorrection});
}
console.log(JSON.stringify({scope:'exact new Y kernel on stock measured joints, not re-rendered candidate',runs},null,2));
