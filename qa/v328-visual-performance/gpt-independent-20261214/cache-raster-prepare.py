"""Extract exact R4 rig code and four original atlases into a new private test directory."""
import json,base64,io,hashlib,sys
from pathlib import Path
from PIL import Image
stock,candidate,root=map(Path,sys.argv[1:4]);root.mkdir(mode=0o700)
raw=stock.read_bytes();assert hashlib.sha256(raw).hexdigest()=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743';s=raw.decode()
new=candidate.read_bytes();assert hashlib.sha256(new).hexdigest()=='d683c58a1f7cb41b2ded71de3b50d3867ac168347bdfaa2350c4d77fa23e236a'
def obj(marker):return json.JSONDecoder().raw_decode(s[s.index(marker)+len(marker):])[0]
rigs=obj('const AF321_RIGS=');rigs.update(obj('Object.assign(AF321_RIGS,'));pack=obj("s.id='AF_ART_PACK';s.text='")
for variant,text in [('old',s),('new',new.decode())]:
 a=text.index('const AF321=(()=>{');b=text.index('\n})();',a)+len('\n})();');block=text[a:b];assert block.count('return {RIGS,STYLE,register')==1
 block=block.replace('return {RIGS,STYLE,register','return {build,af318SkinBegin,RIGS,STYLE,register');(root/(variant+'.cjs')).write_text('const AF321_RIGS='+json.dumps(rigs,separators=(',',':'))+';\n'+block+'\nmodule.exports=AF321;')
for id in ['af37_golge_avcisi','af37_kilicli_asker','af37_dovus_ustasi_ii','af37_elit_kadin_savasci']:
 im=Image.open(io.BytesIO(base64.b64decode(pack['unit.atlas.'+id].split(',',1)[1],validate=True))).convert('RGBA');assert im.size==(512,256);(root/(id+'.rgba')).write_bytes(im.tobytes())
