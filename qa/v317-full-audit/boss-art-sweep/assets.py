from pathlib import Path
from PIL import Image, ImageDraw
from io import BytesIO
import re,json,base64,sys
s=Path(sys.argv[1]).read_text()
get=lambda t:Image.open(BytesIO(base64.b64decode(t.split(',',1)[1]))).convert('RGBA')
out=Path(sys.argv[2])
rows=[]
for a in ['ancient_giant','death_lord','forest_guardian','infernal_behemoth','shadow_stalker','lava_dragon','storm_dragon','venom_hydra','spider_queen']:
 k='boss.'+a
 snippets=re.findall(r'"'+re.escape(k)+r'"\s*[:,]\s*[\'"](data:image/[a-z]+;base64,[A-Za-z0-9+/=]+)',s)
 if snippets:rows.append((k,get(snippets[-1])))
 else:print('not embedded at static key',k)
m=re.search(r'<script id="AFP263_BOSS_ART">.*?\bconst ART=(\{[^\n]+\});',s,re.S)
for k,v in json.loads(m.group(1)).items():
 im=get(v['idle']);rows.append((k,im.crop((0,0,im.width//4,im.height//2))))
o=Image.new('RGB',(768,198*((len(rows)+3)//4)),(37,44,61))
d=ImageDraw.Draw(o)
for i,(key,im) in enumerate(rows):
 p=(i%4*192,i//4*198); print(key,im.size,im.getbbox())
 im.thumbnail((182,166));o.paste(im,(p[0]+(192-im.width)//2,p[1]+6+(166-im.height)//2),im)
 d.text((p[0]+6,p[1]+176),key.replace('boss.','').replace('boss_',''),fill='white')
o.save(out,quality=75)
