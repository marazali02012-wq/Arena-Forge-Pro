import json
from pathlib import Path
from PIL import Image,ImageDraw
dirs=('h03-squad-grave','h03-squad-grave-fix','h03-shield-grave')
results={}
for d,count in zip(dirs,(6,6,18)):
 data=json.loads((Path('..')/d/'proof-fixed/WALK.json').read_text())
 assert data['uses']==[1,1] and not data['errors']
 views={}
 for c in data['trace']:
  fs=c['frames']
  assert max(len(f['rows']) for f in fs)==count
  if count==18: assert any(all(sum(x['lane']==lane for x in f['rows'])==6 for lane in range(3)) for f in fs)
  graves={}
  for f in fs:
   ids=set()
   for g in f['graves']:
    if not g['deathId']:continue
    assert g['deathId'] not in ids
    assert g['deathId'] not in {u['id'] for u in f['rows'] if u['hp']>0}
    ids.add(g['deathId']);graves[g['deathId']]=g
  views[c['seat']]={'width':c['width'],'maxUnits':count,'maxGraves':max(len(f['graves']) for f in fs),'graves':graves}
 if d==dirs[0]:
  assert views[1]['maxGraves']>0 and views[2]['maxGraves']==0
 else:
  a,b=(views[k]['graves'] for k in (1,2))
  assert len(a)>=4 and a.keys()==b.keys()
  assert all(abs(a[x]['x']+b[x]['x']-1)<1e-7 and a[x]['lane']==b[x]['lane'] and a[x]['id']==b[x]['id'] and a[x]['team']!=b[x]['team'] and a[x]['y']==b[x]['y'] for x in a)
 results[d]=views
Path('SONUC.json').write_text(json.dumps(results,indent=2,ensure_ascii=False)+'\n')
o=Image.new('RGB',(806,414),'#181e29'); t=ImageDraw.Draw(o)
for i,(d,n,label) in enumerate(((dirs[0],'B-9.png','Once: ikinci ekranda mezar yok'),(dirs[1],'B-9.png','Sonra: ikinci ekranda mezar var'),(dirs[2],'B-19.png','Kalkanli grup: uc koridor'))):
 p=Path('..')/d/'proof-fixed'/n
 im=Image.open(p).convert('RGB')
 im=im.crop((145,63,655,231)).resize((510,168)) if i==2 else im.crop((160,65,640,237)).resize((392,141))
 x=(i%2)*403+5;y=(i//2)*196
 t.text((x,y+6),label,fill='#ffda98');o.paste(im,(x,y+27))
o.save('GRUP-MEZAR.webp',quality=78)
print({d:{k:(x['maxUnits'],x['maxGraves'],len(x['graves'])) for k,x in v.items()} for d,v in results.items()})
