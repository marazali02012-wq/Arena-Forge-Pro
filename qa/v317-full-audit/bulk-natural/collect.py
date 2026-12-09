from pathlib import Path
from PIL import Image,ImageDraw
import json,re,sys
p=Path(sys.argv[1]);out=Path(sys.argv[2])
r=json.loads((p/'result.json').read_text());m=json.loads((p/'metrics.json').read_text())
assert len(r['start'])==len(r['result'])==len(m)==2
assert sum(y['wins']-x['wins'] for x,y in zip(r['start'],r['result']))==int(r['result'][0]['final']!=0)
assert sum(y['losses']-x['losses'] for x,y in zip(r['start'],r['result']))==int(r['result'][0]['final']!=0)
assert all(x['peakMixedUpper']>=5 and x['damage']>0 and not x['hud'] for x in m)
summary={'sha256':r['sha256'],'elapsed_wall_seconds':r['real_seconds'],'drag_attempts':r['drag_attempts'],'errors':r['errors'],'seats':[]}
for i,(x,y,z) in enumerate(zip(r['start'],r['result'],m)):
 summary['seats'].append(dict(width=740+i*60,seat=y['seat'],outcome=y['consensus'],trophies=[x['trophies'],y['trophies']],wins=y['wins']-x['wins'],losses=y['losses']-x['losses'],reason=y['reason'],settled=y['settled'],metrics={k:v for k,v in z.items() if k not in ('shade','shadowMisses','damagedByUpper')}))
(out/'SONUC.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
gallery=Image.new('RGB',(1350,694),'#10181b');d=ImageDraw.Draw(gallery)
for i,l in enumerate('AB'):
 x=i*675;Data=summary['seats'][i];met=Data['metrics']
 d.text((x+10,10),f"{Data['width']}x360 | Ust koridor: {met['peakMixedUpper']} | Cakisma: {met['hud']}",fill='#f5d298')
 order=sorted(p.glob(f'{l}-peak-*.png'),key=lambda a:int(a.stem.rsplit('-',1)[1]))
 for a,y in ((order[-1],35),(p/f'{l}-NORMAL-RESULT.png',355)):
  im=Image.open(a).convert('RGB');im.thumbnail((665,305),Image.Resampling.LANCZOS)
  gallery.paste(im,(x+5,y))
 d.text((x+10,674),f"{Data['outcome'].upper()} | Kupa {Data['trophies'][0]} > {Data['trophies'][1]} | Yerel test",fill='#c0eaf3')
gallery.save(out/'MAC.webp',quality=81)
