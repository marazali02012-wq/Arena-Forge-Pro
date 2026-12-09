from PIL import Image,ImageDraw
from pathlib import Path
import json
a=Path('base');b=Path('clean')
z,q=[json.loads((p/'SONUC.json').read_text()) for p in [a,b]]
assert len(z['runs'])==len(q['runs'])==2
board=Image.new('RGB',(1380,465),'#0f1924');d=ImageDraw.Draw(board)
for j,(u,v) in enumerate(zip(z['runs'],q['runs'])):
 w=v['width'];assert w==u['width'] and u['entries']==v['entries']
 assert u['featured_offers']==3 and v['featured_offers']==0 and not v['billing']
 assert len(v['tabs'])==6 and not u['errors'] and not v['errors']
 if w==740:
  for i,(p,n,t) in enumerate([(a,'featured','Once: One Cikanlar'),(b,'featured','Sonra: One Cikanlar'),(b,'daily','Yeni: Gunluk Teklifler')]):
   x=460*i;d.text((x+8,8),f'{w}x360 | {t}',fill='#ffe6ad')
   f=Image.open(p/f'{w}-{n}.png').convert('RGB');f.thumbnail((452,222));board.paste(f,(x+4,24))
 else:
  for i,(p,n,t) in enumerate([(a,'featured','Once: One Cikanlar'),(b,'featured','Sonra: One Cikanlar'),(b,'daily','Yeni: Gunluk Teklifler')]):
   x=460*i;d.text((x+8,243),f'{w}x360 | {t}',fill='#ffe6ad')
   f=Image.open(p/f'{w}-{n}.png').convert('RGB');f.thumbnail((452,207));board.paste(f,(x+4,258))
Path('SONUC.json').write_text(json.dumps({'before':z,'after':q},ensure_ascii=False,indent=2)+'\n')
board.save('ONIZLEME.webp',quality=82)
