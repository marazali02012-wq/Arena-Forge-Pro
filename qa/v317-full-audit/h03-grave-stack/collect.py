import json
from pathlib import Path
from PIL import Image,ImageDraw
r=json.loads(Path('proof-fixed/WALK.json').read_text())
assert r['uses']==[1,1] and not r['errors']
summary={}
for c in r['trace']:
 w=c['width'];fs=c['frames'];gs={}
 assert max(len(f['rows']) for f in fs)==18
 for f in fs:
  ids={g['deathId'] for g in f['graves']}
  assert len(ids)==len(f['graves']) and not ids.intersection({u['id'] for u in f['rows'] if u['hp']>0})
  gs.update({g['deathId']:g for g in f['graves']})
 for b in c['badges']:
  assert b['n']>=2
 assert {b['lane'] for b in c['badges']}=={0,1,2}
 summary[w]={'graves':gs,'maxConcurrent':max(len(f['graves']) for f in fs),'badgeLanes':sorted({b['lane'] for b in c['badges']}),'counts':sorted({b['n'] for b in c['badges']}),'observedHitUnits':len({u['id'] for f in fs for u in f['rows'] if u['hit']>0})}
a,b=(summary[x]['graves'] for x in (740,800));assert a.keys()==b.keys() and len(a)>=9
assert all(abs(a[k]['x']+b[k]['x']-1)<1e-9 and a[k]['lane']==b[k]['lane'] and a[k]['team']!=b[k]['team'] and a[k]['y']==b[k]['y'] for k in a)
Path('SONUC.json').write_text(json.dumps(summary,indent=2)+'\n')
o=Image.new('RGB',(808,246),'#17212b');d=ImageDraw.Draw(o)
for j,(k,w,x) in enumerate((('A',740,390),('B',800,180))):
 im=Image.open(f'proof-fixed/{k}-17.png').convert('RGB').crop((x,29,x+205,224)).resize((220,209))
 d.text((j*402+15,9),f'{w} × 360 | ISKELET KALKANLI',fill='#ffdb94')
 o.paste(im,(j*402+91,28))
o.save('MEZAR-SAYI.webp',quality=82)
print([(w,len(v['graves']),v['maxConcurrent'],v['counts'],v['observedHitUnits']) for w,v in summary.items()])
