const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const src=fs.readFileSync('chain3d.js','utf8');
for(const low of [false,true]){
 const a=[],gl={createBuffer:()=>({}),bindBuffer(){},bufferData(k,b){a.push(b)}};
 const w={LOW_POWER_DEVICE:low};
 vm.createContext(w);vm.runInContext(src+'\nglobalThis.mesh=afV310ChainMesh',w);
 const o={gl};assert.equal(w.mesh(o),w.mesh(o));assert.equal(a.length,2);
 const result=a.map((b,i)=>{const n=b.length/21,depth=[];let min=1;
  for(let j=0;j<b.length;j+=21){
   const p=[...b.slice(j,j+3)],q=[...b.slice(j+7,j+10)],r=[...b.slice(j+14,j+17)],
    u=q.map((x,k)=>x-p[k]),v=r.map((x,k)=>x-p[k]),x=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],l=Math.hypot(...x);
   min=Math.min(min,l);const normal=b.slice(j+3,j+6);assert.ok(l>1e-8&&Math.abs(Math.hypot(...normal)-1)<1e-6&&x.reduce((v,t,k)=>v+t*normal[k],0)/l>.99999);
   depth.push(p[1],q[1],r[1]);assert.ok(b[j+6]<0&&b[j+6]===b[j+13]&&b[j+6]===b[j+20]);
  }
  const z=Math.max(...depth)-Math.min(...depth);assert.ok(z>.30);
  assert.equal(n,i===0?(low?264:360):(low?84:230));
  return {triangles:n,minDoubleArea:min,depth:z};
 });
 console.log(JSON.stringify({low,metal:result[0],trail:result[1]}));
}
