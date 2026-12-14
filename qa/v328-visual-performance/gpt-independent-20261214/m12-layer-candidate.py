"""Isolated R4 M12 visible-weapon-layer pilot; not native acceptance or production."""
from pathlib import Path
from PIL import Image,ImageDraw
from hashlib import sha256
import base64,io,json,sys,numpy as np
BASE='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
ID='af37_dovus_ustasi_ii'; KEY='unit.atlas.'+ID
sha=lambda b:sha256(b).hexdigest()
def patch(raw):
 assert sha(raw)==BASE,'unverified R4 input'
 text=raw.decode(); marker="s.id='AF_ART_PACK';s.text='"; pack=json.JSONDecoder().raw_decode(text[text.index(marker)+len(marker):])[0]; old=pack[KEY]
 image=Image.open(io.BytesIO(base64.b64decode(old.split(',',1)[1],validate=True))).convert('RGBA');assert image.size==(512,256)
 arr=np.asarray(image).copy();left=arr[:,:256].copy();assert not arr[:,256:,3].any()
 mask=Image.new('L',(256,256));d=ImageDraw.Draw(mask)
 # Visible shaft and tip only; do not invent hidden pixels under hand or boot.
 d.polygon([(181,47),(204,44),(205,97),(192,120),(184,147),(174,147),(173,137),(177,119),(174,107),(176,94)],fill=255)
 d.polygon([(168,165),(176,167),(173,183),(166,203),(156,223),(151,231),(147,226),(149,220),(156,198),(162,180)],fill=255)
 m=(np.asarray(mask)>0)&(left[:,:,3]>0);assert m.sum()==2265
 arr[:,256:][m]=left[m];arr[:,:256][m]=0
 assert np.array_equal(np.where(m[:,:,None],arr[:,256:],arr[:,:256]),left)
 buf=io.BytesIO();Image.fromarray(arr).save(buf,'WEBP',lossless=True,quality=100,method=6,exact=True)
 assert np.array_equal(np.array(Image.open(io.BytesIO(buf.getvalue())).convert('RGBA')),arr)
 new='data:image/webp;base64,'+base64.b64encode(buf.getvalue()).decode()
 assert raw.count(old.encode())==1
 # Scope the new item box to this exact R4 rig; keep all other fields.
 start=text.index('const AF321_RIGS=')+len('const AF321_RIGS=');rigs=json.JSONDecoder().raw_decode(text[start:])[0];marker='Object.assign(AF321_RIGS,';rigs.update(json.JSONDecoder().raw_decode(text[text.index(marker)+len(marker):])[0]);rig=rigs[ID]
 assert rig['w']==[{'h':'R','t':'spear','p':[[170,225],[180,155],[198,48]],'r':5}]
 oldrig=json.dumps(rig,separators=(',',':'),ensure_ascii=False);assert text.count(oldrig)==1
 rig['w'][0]['box']=[144,44,206,233];newrig=json.dumps(rig,separators=(',',':'),ensure_ascii=False)
 out=raw.replace(old.encode(),new.encode(),1).replace(oldrig.encode(),newrig.encode(),1)
 assert out.replace(newrig.encode(),oldrig.encode(),1).replace(new.encode(),old.encode(),1)==raw
 return out,arr
if __name__=='__main__':
 src,dst=map(Path,sys.argv[1:3]);out,arr=patch(src.read_bytes())
 with dst.open('xb') as f:f.write(out)
 print(sha(out),len(out))
