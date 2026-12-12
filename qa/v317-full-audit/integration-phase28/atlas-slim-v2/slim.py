"""Remove superseded motion pages and losslessly encode accepted sprite sheets as WebP.
Exact clean-A12 input only; retain portrait, death, idle and mesh fallback.
"""
import base64, hashlib, io, json, re, sys
from pathlib import Path
from PIL import Image, features
BASE='e3c89f1c24aca5f65c858436955117af2a8785202ca4911253ac8c1954922627'

def sha(data):return hashlib.sha256(data).hexdigest()
def build(raw):
 if sha(raw)!=BASE:raise ValueError('unexpected source')
 data=raw;patches=[];removed=[];converted=[]
 def replace(a,b):
  nonlocal data
  if data.count(a)!=1:raise ValueError('nonunique replacement')
  data=data.replace(a,b,1);patches.append((a,b))
 def prune(marker,keys):
  i=data.index(marker)+len(marker)
  obj,n=json.JSONDecoder().raw_decode(data[i:].decode('utf8'))
  before=data[i:i+n];assert before==json.dumps(obj,separators=(',',':'),ensure_ascii=False).encode()
  for k in keys:
   v=obj.pop(k);uri=v if isinstance(v,str) else v[-1]
   assert uri.startswith('data:image/')
   removed.append({'key':k,'uri_bytes':len(uri),'sha256':sha(uri.encode())})
  after=json.dumps(obj,separators=(',',':'),ensure_ascii=False).encode()
  replace(marker+before,marker+after)
 prune(b'const embedded=', ['afn_kok_titani/'+s for s in ('walk','attack','hurt')])
 prune(b'const afBatch2DData=Object.freeze(', ['af37_ates_elementali','af37_buz_elementali'])
 a=b'["afn_kehribar_sovalye","afn_sicrayan_kocbasi","afn_zincir_kiran","afn_kirik_kuklaci","afn_kirik_saat_efendisi","afn_donuk_mizrakci","afn_kapi_ustasi"].includes(type)'
 b=a.replace(b'[',b'["afn_kok_titani",',1);replace(a,b)
 # New sprite atlas dimensions and every decoded RGBA byte remain identical.
 regions=[(b'<script data-bundled="af_new_minions.js">',15),(b'<script data-bundled="afp_motor.js">',2)]
 for marker,expected in regions:
  i=data.index(marker);j=data.index(b'</script>',i)
  matches=[m[0] for m in re.finditer(rb'data:image/png;base64,[A-Za-z0-9+/=]+',data[i:j]) if len(m[0])>500000]
  assert len(matches)==expected,(marker,len(matches))
  for uri in matches:
   src=base64.b64decode(uri.split(b',',1)[1],validate=True)
   with Image.open(io.BytesIO(src)) as image:
    rgba=image.convert('RGBA');buf=io.BytesIO();rgba.save(buf,'WEBP',lossless=True,quality=90,method=4,exact=True)
    webp=buf.getvalue()
    with Image.open(io.BytesIO(webp)) as check:
     assert check.size==rgba.size and check.convert('RGBA').tobytes()==rgba.tobytes(),'pixel mismatch'
    new=b'data:image/webp;base64,'+base64.b64encode(webp)
    assert len(new)<len(uri)
    converted.append({'size':list(rgba.size),'before':len(uri),'after':len(new),'old_sha256':sha(src),'new_sha256':sha(webp),'rgba_sha256':sha(rgba.tobytes()),'rgba_equal':True})
   replace(uri,new)
   print('LOSSLESS',len(converted),len(uri),len(new),flush=True)
 rev=data
 for a,b in reversed(patches):
  assert rev.count(b)==1
  rev=rev.replace(b,a,1)
 assert rev==raw
 report={'base_sha256':BASE,'candidate_sha256':sha(data),'before_bytes':len(raw),'after_bytes':len(data),'saved_bytes':len(raw)-len(data),'removed':removed,'converted':converted,'rollback_exact':True,'pillow':Image.__version__,'libwebp':features.version('webp')}
 return data,report
if __name__=='__main__':
 src,out,report=map(Path,sys.argv[1:]);data,r=build(src.read_bytes())
 with out.open('xb') as f:f.write(data)
 report.write_text(json.dumps(r,indent=2));print(json.dumps({k:v for k,v in r.items() if k not in ('removed','converted')},indent=2),flush=True)
