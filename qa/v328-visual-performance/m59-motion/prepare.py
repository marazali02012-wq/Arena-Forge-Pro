from pathlib import Path
import json,hashlib,base64,io,re,sys
from PIL import Image
p=Path(sys.argv[1]);raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()=='ad2639674332739ab035d35e9cf76f4226fb2687843a1307a88c1b2d716046f6'
s=raw.decode();out=Path(__file__).parent
order=[x.split() for x in (out/'order.txt').read_text().splitlines()];assert len(order)==59

def obj(marker):
 i=s.index(marker)+len(marker);return json.JSONDecoder().raw_decode(s[i:])[0]
active=obj('const AF59_SELECTED_IDS=Object.freeze(');assert set(active)=={i for m,i in order} and len(active)==59
rigs=obj('const AF321_RIGS=');rigs.update(obj('Object.assign(AF321_RIGS,'));pack=obj("s.id='AF_ART_PACK';s.text='")
manifest=obj('const manifest=');embedded=obj('const embedded=');assert set(manifest)=={i for m,i in order if i.startswith('afn_')}
# Same exact code used in the game; expose build only in this isolated Node math fixture.
a=s.index('const AF321=(()=>{');b=s.index('\n})();',a)+len('\n})();');block=s[a:b];assert block.count('return {RIGS,STYLE,register')==1
block=block.replace('return {RIGS,STYLE,register','return {build,RIGS,STYLE,register')
(out/'rig-exact.js').write_text('const AF321_RIGS='+json.dumps(rigs,separators=(',',':'))+';\n'+block+'\nmodule.exports=AF321;')
special={'af37_iskelet_savasci':'A13','af37_iskelet_kalkanli':'A14','af37_tas_devi':'A15','af37_ates_elementali':'A06','af37_buz_elementali':'A07'}
rows=[]
for m,i in order:
 if i in manifest:
  assets={k.split('/',1)[1]:v for k,v in embedded.items() if k.startswith(i+'/')};assert 'idle' in assets and 'walk' in assets and 'attack' in assets,(i,list(assets));info={}
  for k,v in assets.items():
   im=Image.open(io.BytesIO(base64.b64decode(v.split(',',1)[1],validate=True))).convert('RGBA');assert im.getchannel('A').getbbox(),(i,k)
   info[k]=list(im.size)
  rows.append({'m':m,'id':i,'route':'AFNewMinions atlas; may have special override','assets':info})
 else:
  assert i in rigs and 'unit.atlas.'+i in pack,i
  im=Image.open(io.BytesIO(base64.b64decode(pack['unit.atlas.'+i].split(',',1)[1],validate=True))).convert('RGBA');assert im.size==(512,256) and im.crop((0,0,256,256)).getchannel('A').getbbox()
  (out/(m+'.rgba')).write_bytes(im.tobytes());rows.append({'m':m,'id':i,'route':special.get(i,'AF321 rig'), 'atlas':list(im.size),'rig':rigs[i]['atk']})
(out/'matrix.json').write_text(json.dumps(rows,indent=2));print('roster',len(rows),'rig',sum(x['route']=='AF321 rig' for x in rows),'special',sum(x['route'].startswith('A0') or x['route'].startswith('A1') for x in rows),'atlas',sum(x['id'] in manifest for x in rows),'embedded',sum(len(x.get('assets',{})) for x in rows))
