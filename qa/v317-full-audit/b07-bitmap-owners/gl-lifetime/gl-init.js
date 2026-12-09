(()=>{
 const rows={}; const contexts=new WeakMap();
 const stat=(name)=>rows[name]??={calls:0,rgbaBytes:0};
 const hook=(P,name,fn)=>{
   const d=P&&Object.getOwnPropertyDescriptor(P,name);
   if(d&&typeof d.value==='function')Object.defineProperty(P,name,{...d,value:fn(d.value)});
 };
 for(const [label,P] of [['webgl',globalThis.WebGLRenderingContext?.prototype],['webgl2',globalThis.WebGL2RenderingContext?.prototype]]){
   for(const k of ['createTexture','deleteTexture','createBuffer','deleteBuffer','drawElements','drawElementsInstanced','drawArraysInstanced']){
    hook(P,k,f=>function(...a){const r=f.apply(this,a);stat(label+'.'+k).calls++;return r;});
   }
   hook(P,'texImage2D',f=>function(...a){
    const ret=f.apply(this,a);const s=a[5],w=a.length<9?(s?.naturalWidth||s?.width):a[3],h=a.length<9?(s?.naturalHeight||s?.height):a[4];
    const r=stat(label+'.texImage2D');r.calls++;
    if(a[2]===this.RGBA&&Number.isFinite(w*h))r.rgbaBytes+=w*h*4;
    return ret;
   });
 }
 window.__b07GLCalls=()=>JSON.parse(JSON.stringify(rows));
})();
