"""Extract exact before/after game modules and unchanged M13 atlas for offline tests."""
from pathlib import Path
import json,base64,io,sys,hashlib
from PIL import Image
before,after,root=map(Path,sys.argv[1:4]);root.mkdir(mode=0o700)
for variant,p,pin in [('before',before,'948c4b4a6aaf923f60fafb317993f33e914ece5dfff81af33873dff90d1fb20c'),('after',after,'92f365858a235b0d77a07d2877a8d4472dc599aa16c643d3e778abb4441c1e86')]:
 raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==pin;s=raw.decode()
 def obj(m):return json.JSONDecoder().raw_decode(s[s.index(m)+len(m):])[0]
 rigs=obj('const AF321_RIGS=');rigs.update(obj('Object.assign(AF321_RIGS,'));pack=obj("s.id='AF_ART_PACK';s.text='");a=s.index('const AF321=(()=>{');b=s.index('\n})();',a)+len('\n})();');block=s[a:b].replace('return {RIGS,STYLE,register','return {build,af318SkinBegin,RIGS,STYLE,register');(root/(variant+'.cjs')).write_text('const AF321_RIGS='+json.dumps(rigs,separators=(',',':'))+';\n'+block+'\nmodule.exports=AF321;');im=Image.open(io.BytesIO(base64.b64decode(pack['unit.atlas.af37_elit_kadin_savasci'].split(',',1)[1],validate=True))).convert('RGBA');assert im.size==(512,256);(root/(variant+'.rgba')).write_bytes(im.tobytes())
assert (root/'before.rgba').read_bytes()==(root/'after.rgba').read_bytes()
