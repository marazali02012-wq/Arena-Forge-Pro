const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const source=fs.readFileSync(__dirname+'/verdant3d.js','utf8');
for(const LOW_POWER_DEVICE of [false,true]){
 let packed;
 const gl={createBuffer:()=>({}),bindBuffer(){},bufferData(_target,a){packed=a;}};
 const c=vm.createContext({gl,LOW_POWER_DEVICE});vm.runInContext(source+'\nresult=afV310VerdantMesh({gl});',c);
 const n=LOW_POWER_DEVICE?260:664;
 assert.equal(packed.length,n*3*7);assert.equal(c.result.count,n*3);
 const w=[[],[],[]];
 for(let i=0;i<packed.length;i+=21){
  const p=packed.slice(i,i+3),q=packed.slice(i+7,i+10),r=packed.slice(i+14,i+17),N=packed.slice(i+3,i+6);
  const a=q.map((x,j)=>x-p[j]),b=r.map((x,j)=>x-p[j]),v=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],len=Math.hypot(...v);
  assert.ok(len>3e-7);
  for(let j=0;j<3;j++){assert.ok(Math.abs(N[j]-v[j]/len)<6e-5);w[j].push(p[j],q[j],r[j]);}
  assert.ok(packed[i+6]<-11.9);
 }
 const bounds=w.map(a=>[Math.min(...a),Math.max(...a)]);assert.ok(bounds.every(([a,b])=>b-a>=.80));
 console.log({LOW_POWER_DEVICE,triangles:n,bounds});
}
