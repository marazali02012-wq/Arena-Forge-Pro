from pathlib import Path
from PIL import Image,ImageDraw
import json,sys
a,b=map(Path,sys.argv[1:]);l,h=[json.loads((x/'SONUC.json').read_text()) for x in (a,b)]
assert len(l['runs'])==len(h['runs'])==2
for x,y in zip(l['runs'],h['runs']):
 assert x['width']==y['width'] and not (x['errors'] or y['errors'])
 assert x['minions']==y['minions']==27 and x['sample']==y['sample'] and x['threshold']==y['threshold']==450
 assert x['credit_delta']==y['credit_delta']==0 and x['ownership_increments']==y['ownership_increments']==1 and y['persisted']
 assert y['receipt_count']==1 and 'KOLEKSİYONA' in y['receipt'] and y['motion']=='none'
 assert list(x['shop'])==list(y['shop']) and len(y['shop'])==6
board=Image.new('RGB',(1048,444),'#111e29');d=ImageDraw.Draw(board)
frames=[(a/'740-claimed.png','ESKI ONAY'),(b/'740-t80.png','80 ms - ACILIS'),(b/'740-t370.png','370 ms - ORTAYA CIKIS'),(b/'740-t730.png','730 ms - TAM BOY')]
for i,(f,caption) in enumerate(frames):
 x=(i%2)*524;y=(i//2)*222
 d.text((x+45,y+5),caption,fill='#ffe0ac')
 v=Image.open(f).convert('RGB').crop((138,25,602,329));v.thumbnail((489,203))
 board.paste(v,(x+(524-v.width)//2,y+18))
board.save('EFEKT.webp',quality=88)
Path('SONUC.json').write_text(json.dumps(dict(before=l,after=h),ensure_ascii=False,indent=2)+'\n')
