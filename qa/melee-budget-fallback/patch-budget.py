from pathlib import Path
import hashlib,json,base64,sys,re
src,assets,poolfile,out=map(Path,sys.argv[1:5]);s=src.read_bytes()
assert hashlib.sha256(s).hexdigest()=='31b40d738eb42ee95ac875823ac217b79189234f23aae727e9a6d9b9f60aca5f'
text=s.decode('utf-8')
a=text.index('const afBatch2DData=Object.freeze(')
z=text.index('function afBatchDraw2D(',a)
original=json.loads(text[a:z].split('Object.freeze(',1)[1].split('),afBatch2DCache=',1)[0])
extra={}
for f in sorted(assets.glob('*.webp')):
 id=f.stem
 m=json.loads(f.with_suffix('.json').read_text()); x,y,w,h=m['crop']
 assert m['x']==128 and m['y']==170 and m['px']==128 and len(m['frames'])==17
 assert m['style'] in {'smash','slash','punch','thrust','bash','stab'}
 extra[id]=[m['style'],w,h,x-128,y-170,'data:image/webp;base64,'+base64.b64encode(f.read_bytes()).decode()]
assert set(extra)=={'af37_ates_elementali','af37_buz_elementali','af37_buz_muhafizi','af37_buz_sovalyesi','af37_cuce_savasci','af37_dovus_ustasi'}
assert not set(original)&set(extra)
factory=poolfile.read_text().split("if(typeof module=",1)[0]
registry=json.dumps({**original,**extra},separators=(',',':'))
fallback=json.dumps(list(original))
loader=factory+'''const afBatch2DData=Object.freeze('''+registry+'''),afLegacyBatchIds=new Set('''+fallback+'''),afBatch2DCache=new Map();
const afBatchBitmapPool=typeof createImageBitmap==='function'?afCreateAttackBitmapPool({
  limit:6_000_000,quietMs:1200,maxPending:2,now:()=>performance.now(),
  decode(src){
    const p=src.indexOf(','),raw=atob(src.slice(p+1)),bytes=new Uint8Array(raw.length);
    for(let i=0;i<raw.length;i++)bytes[i]=raw.charCodeAt(i);
    return createImageBitmap(new Blob([bytes],{type:'image/webp'}));
  }
}):null;
'''
text=text[:a]+loader+text[z:]
old="""  let img=afBatch2DCache.get(id);
  if(!img){
    img=new Image();img.decoding='async';afBatch2DCache.set(id,img);img.src=rec[5];
  }"""
new="""  let img;
  if(afBatchBitmapPool) img=afBatchBitmapPool.get(id,rec);
  else if(afLegacyBatchIds.has(id)){
    img=afBatch2DCache.get(id);
    if(!img){img=new Image();img.decoding='async';afBatch2DCache.set(id,img);img.src=rec[5];}
  }"""
assert text.count(old)==1;text=text.replace(old,new)
old="  if(!img.complete||img.naturalWidth!==4*w||img.naturalHeight!==4*h)return false;"
new="  if(!img||(afBatchBitmapPool?(img.width!==4*w||img.height!==4*h):(!img.complete||img.naturalWidth!==4*w||img.naturalHeight!==4*h)))return false;"
assert text.count(old)==1;text=text.replace(old,new)
out.write_bytes(text.encode('utf-8'));print(hashlib.sha256(out.read_bytes()).hexdigest())
