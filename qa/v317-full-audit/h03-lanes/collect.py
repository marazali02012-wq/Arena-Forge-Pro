from PIL import Image,ImageDraw
from pathlib import Path
import json
dirs=('h03-upper','h03-back','h03-mini')
rows=[json.loads(Path(f'{p}/proof-fixed/h03-result.json').read_text()) for p in dirs]
assert all(x['deployed']==[1,1] and not x['errors'] for x in rows)
assert [len(x) for x in rows[0]['logs']]==[16,14] and all(f['c']==2 for log in rows[0]['logs'] for f in log)
assert rows[1]['logs']==[[],[]]
align=json.loads(Path('h03-back/proof-fixed/ALIGNED.json').read_text())
assert all(abs(g['x']-u['x'])<=9 and g['lane']==2 and u['lane']==1 for g,u in align)
Path('h03-publish/SONUC.json').write_text(json.dumps({'upper':rows[0],'back':rows[1],'backAligned':align,'small':rows[2],'smallAligned':json.loads(Path('h03-mini/proof-fixed/ALIGNED.json').read_text())},indent=2)+'\n')
out=Image.new('RGB',(780,615),'#171e28')
d=ImageDraw.Draw(out)
for row,(folder,name) in enumerate(zip(dirs,('UST / ORTA: ONDEKI MINYON','ORTA / ALT: ARKADAKI MINYON','ORTA / ALT: ISKELET SAVASCI'))):
 for j,(l,w) in enumerate(zip('AB',(740,800))):
  im=Image.open(f'{folder}/proof-fixed/{l}-OVERLAP.png').convert('RGB')
  im.thumbnail((378,170))
  y=205*row
  d.text((5+390*j,y+4),f'{w} px | {name}',fill='#ffda95')
  out.paste(im,(5+390*j+(378-im.width)//2,y+23))
out.save('h03-publish/KORIDOR.webp',quality=73)
