const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const js=fs.readFileSync('soul3d.js','utf8');
for(const low of [false,true]){
 let v;const w={LOW_POWER_DEVICE:low};const s={gl:{createBuffer:()=>({}),bindBuffer(){},bufferData(t,b){v=b;}}};
 vm.createContext(w);vm.runInContext(js+'\n globalThis.mesh=afV310SoulMesh;',w);
 assert.equal(w.mesh(s),w.mesh(s));
 const stats=[];let min=Infinity,z0=Infinity,z1=-Infinity;
 for(let j=0;j<v.length;j+=21){
  const a=[...v.slice(j,j+3)],b=[...v.slice(j+7,j+10)],c=[...v.slice(j+14,j+17)],n=[...v.slice(j+3,j+6)],q=v[j+6];
  const x=b.map((p,i)=>p-a[i]),y=c.map((p,i)=>p-a[i]);
  const cross=[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]],l=Math.hypot(...cross);
  min=Math.min(min,l);z0=Math.min(z0,a[2],b[2],c[2]);z1=Math.max(z1,a[2],b[2],c[2]);
  assert.ok(l>1e-7&&Math.abs(Math.hypot(...n)-1)<1e-6&&cross.reduce((t,p,i)=>t+p*n[i],0)/l>.9999);
  assert.ok(q>=15&&q<63&&v[j+13]===q&&v[j+20]===q);
 }
 assert.equal(v.length/21,low?284:512);
 assert.ok(z1-z0>1);
 console.log({low,triangles:v.length/21,minDoubleArea:min,z0,z1});
}
