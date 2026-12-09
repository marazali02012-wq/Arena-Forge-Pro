from pathlib import Path
import json,sys
from PIL import Image,ImageDraw
a=Path(sys.argv[1]);b=Path(sys.argv[2]);o=[json.loads((p/'SONUC.json').read_text()) for p in (a,b)]
for x,y in zip(o[0]['runs'],o[1]['runs'],strict=True):
 for k in ('width','target','credits','shards','base','parts'):
  assert x[k]==y[k],(k,x,y)
 assert not x['errors'] and not y['errors']
assert [i['width'] for i in o[1]['runs']]==[740,800]
canvas=Image.new('RGB',(978,604),'#101b26');d=ImageDraw.Draw(canvas)
for y,w in enumerate((740,800)):
 for x,(folder,title) in enumerate([(a,'ONCE'),(b,'SONRA')]):
  im=Image.open(folder/f'{w}-reward.png').convert('RGB')
  if w==740:im=im.crop((124,22,615,337))
  else:im=im.crop((150,22,650,337))
  im.thumbnail((476,270))
  ax=x*489;ay=y*302
  d.text((ax+12,ay+8),f'{w}x360 | {title} | '+('25 KUPA' if w==740 else '250 KUPADA TOPLU ALIM'),fill='#ffdf9c')
  canvas.paste(im,(ax+(489-im.width)//2,ay+25))
canvas.save('ONIZLEME.webp',quality=87)
Path('SONUC.json').write_text(json.dumps(dict(before=o[0],after=o[1]),ensure_ascii=False,indent=2)+'\n')
