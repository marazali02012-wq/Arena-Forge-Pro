from pathlib import Path
import json,hashlib,sys
src,data,out=map(Path,sys.argv[1:])
raw=src.read_bytes()
sha=hashlib.sha256(raw).hexdigest()
assert sha in {'080766af18f6946d2aa83358166610a353776f6d0f97cfd69b9f4d3eb6b2c27d','fba8489ce35a9a104d56a5dcf45ec0c3c3fcbaf0d0768f83560859be74a374ae'},sha
d=json.loads(data.read_text())
assert d['sourceSha']=='fba8489ce35a9a104d56a5dcf45ec0c3c3fcbaf0d0768f83560859be74a374ae'
assert d['listed']==59 and d['inputs']==len(d['table'])==69 and not(d['errors'] or d['pageErrors'] or d['collisions'])
table={}
for key,item in d['table'].items():
 m=item['meta']; b=m['b']
 table[key]=[item['width'],item['height'],b['x'],b['y'],b['w'],b['h'],m['coreTop'],m['base'],m['footX'],m['coreH']]
source=b'function af320Measure(image){\n'
replacement=b'''/* Exact measured bounds for the packaged static art. The conservative signature identifies
   known embedded assets; novel dimensions/other sources use the original alpha scan.
   This is a visual cache key, not a cryptographic identity or an acceptance check. */
function af320MeasureCatalog(image){
  const src=image.currentSrc||image.src,w=image.naturalWidth,h=image.naturalHeight;
  if(!w||!h||!src||!src.startsWith('data:image/'))return null;
  const n=src.length;
  const key=n+':'+[.03,.13,.23,.33,.43,.53,.63,.73,.83,.93].map(x=>src.slice(Math.floor(n*x),Math.floor(n*x)+8)).join('');
  const catalog=af320MeasureCatalog.table||(af320MeasureCatalog.table='''+json.dumps(table,separators=(',',':'),ensure_ascii=True).encode()+b''');
  const a=catalog[key];
  if(!a||a[0]!==w||a[1]!==h)return null;
  return {b:{x:a[2],y:a[3],w:a[4],h:a[5]},coreTop:a[6],base:a[7],footX:a[8],coreH:a[9]};
}
function af320Measure(image){
  const existing=af320MeasureCatalog(image);
  if(existing)return existing;
'''
assert raw.count(source)==1
out.write_bytes(raw.replace(source,replacement,1))
print(hashlib.sha256(out.read_bytes()).hexdigest())
