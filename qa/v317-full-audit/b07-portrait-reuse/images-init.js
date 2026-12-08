(() => {
 const phase=()=>window.__AF39?.playing?.()?'battle':'menu';
 const info={phase:'boot',src:[],bitmap:[],close:0};window.afpImageAudit=info;
 let imgSerial=0;const known=new WeakMap();
 const mark=()=>({phase:phase(),round:info.phase,stack:String(new Error().stack||'').split('\n').slice(3,7).map(x=>x.replace(/https?:\/\/[^/]+/g,'<local>')).join('|')});
 function saved(im,value){
  if(info.src.length>=9000)return;
  const s=String(value||'');if(!known.has(im))known.set(im,++imgSerial);
  const fingerprint=s.slice(0,22)+':'+s.length+':'+s.slice(45,59)+':'+s.slice(-18);
  const row={...mark(),img:known.get(im),key:fingerprint,kind:s.startsWith('data:image/')?'embedded':'other',size:s.length};
  info.src.push(row);
  im.addEventListener('load',()=>{row.w=im.naturalWidth;row.h=im.naturalHeight;},{once:true});
 }
 const prop=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');
 if(prop?.set)Object.defineProperty(HTMLImageElement.prototype,'src',{...prop,set(v){saved(this,v);return prop.set.call(this,v);}});
 const set=Element.prototype.setAttribute;
 Element.prototype.setAttribute=function(k,v){if(this instanceof HTMLImageElement&&String(k).toLowerCase()==='src')saved(this,v);return set.call(this,k,v);};
 const cbm=window.createImageBitmap;
 if(typeof cbm==='function')window.createImageBitmap=function(...args){
  if(info.bitmap.length>=9000)return cbm.apply(this,args);
  const row={...mark(),kind:args[0]?.constructor?.name??'unknown'};
  info.bitmap.push(row);
  return cbm.apply(this,args).then(x=>{row.w=x.width;row.h=x.height;return x;});
 };
 if(typeof ImageBitmap!=='undefined'){
  const cb=ImageBitmap.prototype.close;
  ImageBitmap.prototype.close=function(...args){info.close++;return cb.apply(this,args);};
 }
})();
