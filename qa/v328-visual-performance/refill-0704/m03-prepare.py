from PIL import Image
import hashlib,re,io,base64,json
from pathlib import Path
import sys
b=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(b).hexdigest()=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
def extract(start,end):
 i=b.index(start); return b[i:b.index(end,i)]
id=b'af37_orman_okcu'
rig=json.JSONDecoder().raw_decode(b[b.index(b'"'+id+b'":{',b.index(b'Object.assign(AF321_RIGS,{"af37_kilicli_asker"'))+len(id)+3:][:2000].decode())[0]
a=base64.b64decode(re.search(rb'unit.atlas.'+id+rb'":"data:image/webp;base64,([^"]+)',b)[1])
im=Image.open(io.BytesIO(a)).convert('RGBA'); assert im.size==(512,256)
Path('atlas.rgba').write_bytes(im.tobytes())
test=extract(b'const AF321=(()=>{',b'</script>')
pos=extract(b'function af285PoseOf(u)',b'window.__AF285Pose=')
raw=extract(b'AF285_DEFS.af37_orman_okcu={',b'\n};')+b'\n};'
Path('source.json').write_text(json.dumps(dict(rig=rig,test=test.decode(),pos=pos.decode(),definition=raw.decode(),sha=hashlib.sha256(a).hexdigest())))
