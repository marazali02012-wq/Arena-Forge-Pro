"""Extract private exact source rig and original atlas for M10/M11, no public art."""
from pathlib import Path
from hashlib import sha256
import json,base64,io,sys
from PIL import Image
PINS=['64fbc0db644eefba2d8f538859310cb736f4418ae49be5058a89a80f9726e59d','d0f06522a53ea3499ae6fed79e54e4a8b94f265e8fbeae1a13539d8fbb905696']
ids=['af37_kizil_duellocu','af37_dovus_ustasi'];root=Path(sys.argv[3]);root.mkdir(mode=0o700)
for label,pin,path in zip(['old','new'],PINS,sys.argv[1:3]):
 raw=Path(path).read_bytes();assert sha256(raw).hexdigest()==pin;s=raw.decode()
 def obj(m):return json.JSONDecoder().raw_decode(s[s.index(m)+len(m):])[0]
 rigs=obj('const AF321_RIGS=');rigs.update(obj('Object.assign(AF321_RIGS,'));pack=obj("s.id='AF_ART_PACK';s.text='")
 i=s.index('const AF321=(()=>{');j=s.index('\n})();',i)+len('\n})();');block=s[i:j];assert block.count('return {RIGS,STYLE,register')==1
 block=block.replace('return {RIGS,STYLE,register','return {build,af318SkinBegin,RIGS,STYLE,register');(root/(label+'.cjs')).write_text('const AF321_RIGS='+json.dumps(rigs,separators=(',',':'))+';\n'+block+'\nmodule.exports=AF321;')
 for id in ids:
  img=Image.open(io.BytesIO(base64.b64decode(pack['unit.atlas.'+id].split(',',1)[1],validate=True))).convert('RGBA');assert img.size==(512,256);p=root/(id+'.rgba');b=img.tobytes()
  if p.exists():assert p.read_bytes()==b,'atlas changed'
  else:p.write_bytes(b)
 print(label,pin,'two original atlases exact')
