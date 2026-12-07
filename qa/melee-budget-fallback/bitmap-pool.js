/* Render-only, owns its ImageBitmaps and explicitly releases retired entries. */
function afCreateAttackBitmapPool({limit,quietMs=1200,maxPending=2,now,decode}){
  const entries=new Map(),failed=new Set();
  let bytes=0,peak=0,pending=0,evictions=0;
  function remove(id,e){
    if(!e.bitmap)return false;
    entries.delete(id);bytes-=e.cost;e.bitmap.close();return true;
  }
  function releaseReady(){for(const [id,e] of entries)remove(id,e);}
  function get(id,rec){
    const at=now(),old=entries.get(id);
    if(old){old.at=at;return old.bitmap;}
    if(failed.has(id)||pending>=maxPending)return null;
    const w=rec[1]*4,h=rec[2]*4,cost=w*h*4;
    if(!Number.isSafeInteger(cost)||!(cost>0)||cost>limit)return null;
    while(bytes+cost>limit){
      let victim=null;
      for(const [key,e] of entries)if(e.bitmap&&at-e.at>=quietMs&&(!victim||e.at<victim[1].at))victim=[key,e];
      if(!victim)return null;
      remove(...victim);evictions++;
    }
    const e={cost,at,bitmap:null,ready:null};
    entries.set(id,e);bytes+=cost;peak=Math.max(peak,bytes);pending++;
    e.ready=Promise.resolve().then(()=>decode(rec[5])).then(bitmap=>{
      if(bitmap.width!==w||bitmap.height!==h){bitmap.close();throw new Error('attack atlas dimensions');}
      e.bitmap=bitmap;
      return bitmap;
    }).catch(()=>{failed.add(id);entries.delete(id);bytes-=cost;return null;}).finally(()=>{pending--;});
    return null;
  }
  return {get,releaseReady,peek:(id)=>entries.get(id)?.bitmap||null,wait:(id)=>entries.get(id)?.ready||Promise.resolve(null),
    stats:()=>({bytes,peak,pending,evictions,ready:[...entries.values()].filter(e=>e.bitmap).length,limit})};
}
if(typeof module==='object'&&module.exports)module.exports=afCreateAttackBitmapPool;
