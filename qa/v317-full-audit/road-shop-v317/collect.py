from pathlib import Path
from PIL import Image,ImageDraw
import json,sys
a,b=map(Path,sys.argv[1:]); r,s=[json.loads((p/'SONUC.json').read_text()) for p in [a,b]]
assert len(r['runs'])==len(s['runs'])==2
summary={'before':r['sha256'],'candidate':s['sha256'],'comparisons':[]}
board=Image.new('RGB',(1250,1200),'#0e141d');d=ImageDraw.Draw(board)
for i,(x,y) in enumerate(zip(r['runs'],s['runs'])):
 w=y['width']; assert w==x['width'] and not x['errors'] and not y['errors']
 assert x['minions']==y['minions']==27 and not any((x['missing_art'],y['missing_art']))
 assert x['threshold']==y['threshold'] and x['sample']==y['sample']
 assert x['ownership_increments']==y['ownership_increments']==1 and x['credit_delta']==y['credit_delta']==0 and x['persisted'] and y['persisted']
 assert x['receipt_count']==0 and y['receipt_count']==1
 assert all(not f['enabled'] and not f['clipX'] for f in y['shop'].values())
 summary['comparisons'].append({'before':x,'after':y})
 for j,(panel,label) in enumerate([('shop-featured','Magaza'),('claimed','Kupa odulu')]):
  v=i*600+j*298
  d.text((9,v+8),f'{w}x360 / {label} | Once (sol) - Sonra (sag)',fill='#ffe4aa')
  for k,p in enumerate([a,b]):
   f=Image.open(p/f'{w}-{panel}.png').convert('RGB');f.thumbnail((620,263));board.paste(f,(k*625+4+(620-f.width)//2,v+28))
board.save('ONIZLEME.webp',quality=81)
Path('SONUC.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
