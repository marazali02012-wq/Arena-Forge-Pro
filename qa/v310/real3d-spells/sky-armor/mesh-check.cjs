const assert=require('node:assert/strict'),{readFileSync}=require('node:fs'),vm=require('node:vm');
const source=readFileSync(__dirname+'/armor3d.js','utf8');
for(const LOW_POWER_DEVICE of [false,true]){
 let packed;
 const gl={createBuffer:()=>({}),bindBuffer(){},bufferData(_target,a){packed=a;}};
 const c=vm.createContext({gl,LOW_POWER_DEVICE});
 vm.runInContext(source+'\nresult=afV310ArmorMesh({gl});',c);
 const n=LOW_POWER_DEVICE?240:424;
 assert.equal(packed.length,n*3*7);assert.equal(c.result.count,n*3);
 const mins=[Infinity,Infinity,Infinity],maxs=mins.map(x=>-x);
 for(let i=0;i<packed.length;i+=21){
  const p=packed.slice(i,i+3),q=packed.slice(i+7,i+10),r=packed.slice(i+14,i+17),normal=packed.slice(i+3,i+6);
  assert.ok([p,q,r,normal].every(v=>v.every(Number.isFinite)));
  const v=q.map((x,j)=>x-p[j]),w=r.map((x,j)=>x-p[j]),a=[v[1]*w[2]-v[2]*w[1],v[2]*w[0]-v[0]*w[2],v[0]*w[1]-v[1]*w[0]];
  const l=Math.hypot(...a);
  assert.ok(l>1e-5);
  for(let j=0;j<3;j++){
   assert.ok(Math.abs(normal[j]-a[j]/l)<2e-6);
   mins[j]=Math.min(mins[j],p[j],q[j],r[j]);maxs[j]=Math.max(maxs[j],p[j],q[j],r[j]);
  }
  assert.ok(packed[i+6]<-6&&packed[i+6]>-9);
 }
 assert.ok(maxs.every((x,j)=>x-mins[j]>.75),'three independent spatial axes');
 console.log(JSON.stringify({LOW_POWER_DEVICE,triangles:n,bounds:[mins,maxs]}));
}
