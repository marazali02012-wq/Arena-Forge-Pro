"""Apply opt-in M01 V3 test renderer to bit-exact V316 source; no simulation edits."""
import base64,hashlib,json,sys
from pathlib import Path
src,out=map(Path,sys.argv[1:3]); assert src.resolve()!=out.resolve()
p=Path(__file__).parent
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='28ea48b8149f5c5ecfdde43f1691c644cb443b01943e432bf5fc33eb597e4687'
s=raw.decode()
meta=json.loads((p/'atlas.json').read_text())
assert set(meta)>=set(('idle','walk','attack','hurt')) and all(len(meta[k])==8 for k in ('idle','walk','attack','hurt'))
key='af37_kilicli_asker'; hook=' const frames = 8;'
assert s.count(hook)==1 and key+'/walk' not in s
q='\n const m01AtlasV3 = window.__AF_M01_V3_CANDIDATE === true;\n if(m01AtlasV3){\n   manifest['+json.dumps(key)+']=1;\n   geometry['+json.dumps(key)+']='+json.dumps(meta,separators=(',',':'))+';\n'
for k in ('idle','walk','attack','hurt'):
 art=(p/(k+'.webp')).read_bytes()
 assert art[:4]==b'RIFF' and art[8:12]==b'WEBP'
 q+='   embedded['+json.dumps(key+'/'+k)+']='+json.dumps('data:image/webp;base64,'+base64.b64encode(art).decode())+';\n'
q+=' }\n';s=s.replace(hook,q+hook)
for a,b in [
 ("if (((type === 'afn_alize_bicakli'","if (m01AtlasV3 && type==='af37_kilicli_asker' ? direction<0 : ((type === 'afn_alize_bicakli'"),
 (" function drawFallen(f, ctx, x, y, px) {\n   if (!has(f.heroType))"," function drawFallen(f, ctx, x, y, px) {\n   if(m01AtlasV3 && f.heroType==='af37_kilicli_asker')return false;\n   if (!has(f.heroType))")]:
 assert s.count(a)==1
 s=s.replace(a,b)
out.write_bytes(s.encode())
