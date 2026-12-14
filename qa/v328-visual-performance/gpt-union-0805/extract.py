from pathlib import Path
import json,sys,mmap,re,subprocess,hashlib
from PIL import Image
import base64,io
p=Path(sys.argv[1]);root=Path(sys.argv[2]);assert root.is_dir()
with p.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as v:
 def obj(marker):
  i=v.find(marker)+len(marker);j=v.find(b';',i);return json.JSONDecoder().raw_decode(v[i:j].decode())[0]
 rigs=obj(b'const AF321_RIGS=');rigs.update(obj(b'Object.assign(AF321_RIGS,'));i=v.find(b'const AF321=(()=>{');j=v.find(b'\n})();',i)+len(b'\n})();');block=v[i:j].decode();block=block.replace('return {RIGS,STYLE,register','return {build,af318SkinBegin,RIGS,STYLE,register');(root/'combined.cjs').write_text('const AF321_RIGS='+json.dumps(rigs,separators=(',',':'))+';\n'+block+'\nmodule.exports=AF321;')
 marker=b'"unit.atlas.af37_dovus_ustasi_ii":"';i=v.find(marker)+len(marker);j=v.find(b'"',i);im=Image.open(io.BytesIO(base64.b64decode(v[i:j].split(b',',1)[1],validate=True))).convert('RGBA');assert im.size==(512,256);(root/'m12.rgba').write_bytes(im.tobytes())
base=Path(sys.argv[3])
with p.open('rb') as a,base.open('rb') as b,mmap.mmap(a.fileno(),0,access=mmap.ACCESS_READ) as v,mmap.mmap(b.fileno(),0,access=mmap.ACCESS_READ) as old:
 def scripts(v):return list(re.finditer(rb'<script\b[^>]*>(.*?)</script\s*>',v,re.I|re.S))
 x,y=scripts(v),scripts(old);assert len(x)==len(y);changed=0
 for m,n in zip(x,y):
  if hashlib.sha256(m.group(1)).digest()==hashlib.sha256(n.group(1)).digest():continue
  changed+=1;c=subprocess.run(['node','--check'],input=m.group(1),capture_output=True);assert c.returncode==0,c.stderr[-1000:]
 print('scripts',len(x),'changed and syntax checked',changed)
