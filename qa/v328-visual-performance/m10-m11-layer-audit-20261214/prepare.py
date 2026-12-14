"""Extract the two original atlases and exact AF321 closure from private 56/59 source."""
from pathlib import Path
from hashlib import sha256
from PIL import Image
import base64,io,json,sys
root=Path(sys.argv[2]);root.mkdir(mode=0o700,exist_ok=True)
raw=Path(sys.argv[1]).read_bytes();assert sha256(raw).hexdigest()=='64fbc0db644eefba2d8f538859310cb736f4418ae49be5058a89a80f9726e59d'
s=raw.decode()
def obj(marker):return json.JSONDecoder().raw_decode(s[s.index(marker)+len(marker):])[0]
rigs=obj('const AF321_RIGS=');rigs.update(obj('Object.assign(AF321_RIGS,'));pack=obj("s.id='AF_ART_PACK';s.text='")
i=s.index('const AF321=(()=>{');j=s.index('\n})();',i)+len('\n})();');block=s[i:j];assert block.count('return {RIGS,STYLE,register')==1
block=block.replace('return {RIGS,STYLE,register','return {af318SkinBake,af318SkinTexture,build,af318SkinBegin,RIGS,STYLE,register')
(root/'old.cjs').write_text('const AF321_RIGS='+json.dumps(rigs,separators=(',',':'))+';\n'+block+'\nmodule.exports=AF321;')
for id,pin in [('af37_kizil_duellocu','36c161b4175ff2c03ed5bd446c786a832bb9e34c5522acfb730e7f15f7f235a6'),('af37_dovus_ustasi','e1fcf9a164ca8baab71709c9e9ece54b5f6de526c66ce28b8e67176c76908ea4')]:
 im=Image.open(io.BytesIO(base64.b64decode(pack['unit.atlas.'+id].split(',',1)[1],validate=True))).convert('RGBA');assert im.size==(512,256)
 data=im.tobytes();assert sha256(data).hexdigest()==pin;(root/(id+'.rgba')).write_bytes(data)
print('Exact source and original RGBA verified')
