from pathlib import Path
import json,base64,sys,io
from PIL import Image
txt=Path(sys.argv[1]).read_text()
def read(key):return json.JSONDecoder().raw_decode(txt[txt.index(key)+len(key):])[0]
id='afn_kutup_kiricisi'
geo=read(' const geometry=')[id];assets=read(' const embedded=')
for st in ('idle','attack','hurt'):
 q=assets.get(id+'/'+st)
 if not q:continue
 im=Image.open(io.BytesIO(base64.b64decode(q.split(',')[1]))).convert('RGBA');im.save('/tmp/arena-m24-'+st+'.png');print(st,im.size,geo[st])
Path('geometry.json').write_text(json.dumps(geo,separators=(',',':')))
