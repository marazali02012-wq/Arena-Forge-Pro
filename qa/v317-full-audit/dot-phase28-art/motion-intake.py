"""Auth and alpha QA for existing private A03 motion archives. No files emitted."""
from pathlib import Path
import hashlib, io, json, sys, zipfile
from PIL import Image
PIN='53ed2e473015581e61bf87b95f3693eeb2f48f635f9864fb64af216e72b22b0f'
s=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest()==PIN
with zipfile.ZipFile(io.BytesIO(s)) as z:
 assert z.testzip() is None
 manifest=json.loads(z.read('manifest.json')); summary={}
 for name,g in manifest['groups'].items():
  items=[]
  assert hashlib.sha256(z.read(g['source'])).hexdigest()==g['sha256']
  for f in g['frames']:
   d=z.read(f['file']); assert hashlib.sha256(d).hexdigest()==f['sha256']
   im=Image.open(io.BytesIO(d)); assert im.mode=='RGBA'
   alpha=im.getchannel('A'); box=alpha.getbbox(); assert box and alpha.getextrema()[0]==0
   items.append([f['index'],im.size,box])
  summary[name]=items
 assert {k:len(v) for k,v in summary.items()}=={'walk':12,'attack':12,'ground_effect':5}
 print(json.dumps({'archive_sha256':PIN,'verified_manifest_records':32,'inputs':summary},ensure_ascii=False))
