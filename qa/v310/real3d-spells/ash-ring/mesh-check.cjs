'use strict';
const vm=require('node:vm'),fs=require('node:fs'),assert=require('node:assert/strict');
for(const low of [false,true]){
 const blobs=[],s={gl:{createBuffer:()=>blobs.length,bindBuffer:()=>{},bufferData:(unused,x)=>blobs.push(x)}};
 const ctx=vm.createContext({s,LOW_POWER_DEVICE:low});
 const res=vm.runInContext(fs.readFileSync('ash3d.js','utf8')+'\n[afV310AshMesh(s),afV310AshMesh(s)]',ctx);
 assert.equal(res[0],res[1]);
 for(const blob of blobs){
  assert.equal(blob.length%21,0);
  for(let i=0;i<blob.length;i+=7){
   const [x,y,z,nx,ny,nz,m]=blob.slice(i,i+7);
   assert.ok(Number.isFinite(x+y+z+m)&&Math.abs(x+y*.34/.59*.25)<=1.03&&Math.abs(y)<=1.02&&z>=-.1&&z<1.5);
   assert.ok(Math.abs(Math.hypot(nx,ny,nz)-1)<1e-6);
  }
 }
 assert.equal(blobs.length,3);
 const tris=blobs.map(x=>x.length/21);
 assert.deepEqual(tris,low?[180,180,42]:[276,414,60]);
 console.log(JSON.stringify({low,tris,uploadedBuffers:blobs.length,finite:true,allFaceNormalsUnit:true}));
}
