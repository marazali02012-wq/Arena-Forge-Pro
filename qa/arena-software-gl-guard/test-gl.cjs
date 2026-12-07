'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const src=fs.readFileSync(process.argv[2],'utf8');
const start=src.indexOf('function glInit(){'),end=src.indexOf('function glKind(',start);
assert(start>=0&&end>start);
function run(name,{force=false,blockedInfo=false}={}){
 let requests=0,shaders=0;
 const gl={RENDERER:1,getExtension:()=>blockedInfo?null:{UNMASKED_RENDERER_WEBGL:2},getParameter:k=>k===2?name:(blockedInfo?'WebKit WebGL':name),createProgram(){shaders++;throw Error('stub stop after real GPU branch')},};
 const diag={},ctx={diag,window:{__AF321_FORCE_2D:force},document:{createElement(){requests++;return {getContext:()=>gl};}},glTried:false,gl:null,glCanvas:null,console:{warn(){}}};
 // VM isolates the actual extracted game function; the synthetic renderer never plays a match.
 vm.createContext(ctx);vm.runInContext(src.slice(start,end),ctx);ctx.glInit();ctx.glInit();
 return {requests,shaders,diag};
}
assert.deepEqual(run('ARM Mali-G52',{force:true}),{requests:0,shaders:0,diag:{}});
for(const s of ['ANGLE (Google SwiftShader Vulkan)','llvmpipe (LLVM 14)','Lavapipe']){const r=run(s);assert.equal(r.requests,1);assert.equal(r.shaders,0);assert.equal(r.diag.glError,'software-webgl-canvas');}
for(const [id,opts] of [['Mali-G52',{}],['Adreno',{}],['unavailable',{blockedInfo:true}]]){const r=run(id,opts);assert.equal(r.requests,1);assert.equal(r.shaders,1);assert.equal(r.diag.rendererKind,'other');}
console.log('Software vs physical renderer and forced Canvas guards: 7 synthetic cases passed');
