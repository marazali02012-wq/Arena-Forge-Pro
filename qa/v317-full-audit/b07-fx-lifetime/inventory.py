"""Inventory actual embedded ability sprites without measuring process RSS."""
import base64,hashlib,io,json,re,sys
from pathlib import Path
from PIL import Image
d=Path(sys.argv[1]).read_bytes(); pat=rb'const AFP298_SHEETS = (\[.*?\]);'
r=re.search(pat,d);assert r
urls=json.loads(r[1]); rows=[]
for i,x in enumerate(urls):
 if x is None: continue
 assert x.startswith('data:image/webp;base64,')
 raw=base64.b64decode(x.split(',',1)[1],validate=True)
 im=Image.open(io.BytesIO(raw));im.load()
 rows.append(dict(index=i,width=im.width,height=im.height,encoded_bytes=len(raw),rgba_estimate=im.width*im.height*4,sha256=hashlib.sha256(raw).hexdigest()))
# MAP entries include braces: slice bounded by the following registry.
i=d.index(b'const AFP298_MAP'); j=d.index(b'const AFP298_IMG',i)
refs=sorted({int(v) for v in re.findall(rb'\bs:(\d+)',d[i:j])})
assert refs and set(refs)<={v["index"] for v in rows}
z=dict(html_sha256=hashlib.sha256(d).hexdigest(),ability_sheets=rows,mapped_indexes=refs,mapped_rgba_estimate=sum(v['rgba_estimate'] for v in rows if v['index'] in refs))
print(json.dumps(z,indent=2))
