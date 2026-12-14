from pathlib import Path
import sys,json,base64,io,hashlib
from PIL import Image,ImageDraw
root=Path(sys.argv[2]);raw=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(raw).hexdigest()=='18b02991c5d9b14cc5f3837cf086305ff9302adc7e7113240d84ac9a6b56f483';s=raw.decode()
def obj(marker):return json.JSONDecoder().raw_decode(s[s.index(marker)+len(marker):])[0]
rigs=obj('const AF321_RIGS=');rigs.update(obj('Object.assign(AF321_RIGS,'));pack=obj("s.id='AF_ART_PACK';s.text='");active=obj('const AF59_SELECTED_IDS=Object.freeze(');embedded=obj('const embedded=');manifest=obj('const manifest=');assert len(active)==59 and len(set(active))==59
start=s.index('const AF321=(()=>{');end=s.index('\n})();',start)+len('\n})();');block=s[start:end].replace('return {RIGS,STYLE,register','return {build,af318SkinBegin,RIGS,STYLE,register');(root/'rig.cjs').write_text('const AF321_RIGS='+json.dumps(rigs,separators=(',',':'))+';\n'+block+'\nmodule.exports=AF321;')
rows=[]; thumbs=[]
for k in active:
 def im(uri):return Image.open(io.BytesIO(base64.b64decode(uri.split(',',1)[1],validate=True))).convert('RGBA')
 if k in rigs and 'unit.atlas.'+k in pack:
  a=im(pack['unit.atlas.'+k]);assert a.size==(512,256) and a.crop((0,0,256,256)).getchannel('A').getbbox();(root/(k+'.rgba')).write_bytes(a.tobytes());rows.append({'id':k,'route':'rig','atlas':list(a.size),'equip':bool(a.crop((256,0,512,256)).getchannel('A').getbbox())});thumbs.append(a.crop((0,0,256,256)))
 else:
  assert k in manifest; clips={name.split('/',1)[1]:uri for name,uri in embedded.items() if name.startswith(k+'/')};assert {'idle','walk','attack','hurt','death'}<=set(clips);r={}
  for name,uri in clips.items():
   a=im(uri);assert a.getchannel('A').getbbox(),(k,name);r[name]=list(a.size)
  rows.append({'id':k,'route':'atlas','clips':r});a=im(clips['idle']);thumbs.append(a.crop((0,0,a.width//4,a.height//2)))
(root/'roster.json').write_text(json.dumps(rows,indent=2));print('roster',len(rows),'rig',sum(r['route']=='rig' for r in rows),'atlas',sum(r['route']=='atlas' for r in rows),'clips',sum(len(r.get('clips',{})) for r in rows))
canvas=Image.new('RGB',(960,((len(rows)+7)//8)*118),'#222a35');d=ImageDraw.Draw(canvas)
for i,(r,a) in enumerate(zip(rows,thumbs)):
 x=(i%8)*120;y=(i//8)*118;a.thumbnail((104,93));canvas.paste(a,(x+(120-a.width)//2,y+3),a);d.text((x+4,y+97),r['id'].replace('af37_','').replace('afn_','')[:18],fill='white')
canvas.save(root/'roster.png')
