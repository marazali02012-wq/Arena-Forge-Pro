(()=>{
 const owners=new WeakMap(), rows=Object.create(null);
 const row=(name)=>rows[name]??={requests:0,ready:0,closed:0,pending:0,failed:0,bytesCreated:0,bytesExplicitlyClosed:0,highOutstanding:0};
 const raw=window.createImageBitmap, origClose=ImageBitmap.prototype.close;
 window.createImageBitmap=function(input,...args){
  const kind=input instanceof Blob?'attack-blob':input instanceof HTMLImageElement?'hd-image':'other';
  const r=row(kind);r.requests++;r.pending++;
  return raw.call(this,input,...args).then(bitmap=>{
    r.pending--;r.ready++;
    const bytes=bitmap.width*bitmap.height*4;
    owners.set(bitmap,{kind,bytes});
    r.bytesCreated+=bytes;r.highOutstanding=Math.max(r.highOutstanding,r.bytesCreated-r.bytesExplicitlyClosed);
    return bitmap;
  },e=>{r.pending--;r.failed++;throw e;});
 };
 ImageBitmap.prototype.close=function(...args){
  const r=owners.get(this); const out=origClose.apply(this,args);
  if(r){const c=row(r.kind);c.closed++;c.bytesExplicitlyClosed+=r.bytes;owners.delete(this);}
  return out;
 };
 window.__b07Owners=()=>JSON.parse(JSON.stringify(rows));
})();
