const vm=require('node:vm'),fs=require('node:fs'),assert=require('node:assert/strict');
for(const low of [false,true]){
 const arr=[],s={gl:{createBuffer:()=>arr.length,bindBuffer:()=>{},bufferData:(unused,d)=>arr.push(d)}};
 const ctx=vm.createContext({s,LOW_POWER_DEVICE:low});
 const pair=vm.runInContext(fs.readFileSync('surge3d.js','utf8')+'\n[afV310SurgeMesh(s),afV310SurgeMesh(s)]',ctx);
 assert.equal(pair[0],pair[1]);assert.equal(arr.length,3);
 for(const a of arr){
  assert.equal(a.length%21,0);for(let i=0;i<a.length;i+=7){
   const [x,y,z,nx,ny,nz,k]=a.slice(i,i+7);
   assert.ok(Number.isFinite(x+y+z+k)&&Math.abs(Math.hypot(nx,ny,nz)-1)<1e-6);
  }
 }
 const tris=arr.map(r=>r.length/21);
 assert.deepEqual(tris,low?[90,43,36]:[270,70,72]);
 console.log({low,triangles:tris,finite:true,faceNormals:true,cached:true});
}
for(const low of [false,true]){
 const a=[],s={gl:{createBuffer:()=>a.length,bindBuffer:()=>{},bufferData:(z,d)=>a.push(d)}};
 vm.runInNewContext(fs.readFileSync('surge3d.js','utf8')+'\nafV310SurgeMesh(s)',{s,LOW_POWER_DEVICE:low});
 for(const d of [1,-1]){
  let front=-Infinity;
  for(const b of a)for(let i=0;i<b.length;i+=7)front=Math.max(front,1.08*23*b[i]+d*46*.10*b[i+1]);
  assert.ok(front<0,'full reach mesh may not extend past native edge');
  console.log({low,d,furthestPixelFromNativeEdge:front.toFixed(2)});
 }
}
