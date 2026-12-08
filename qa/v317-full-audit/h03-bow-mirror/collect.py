import json,math
from pathlib import Path
from PIL import Image,ImageDraw
base=Path('..')
res={}
def first(items):
 out={}
 for p in items:out.setdefault((p['id'],p['t0']),p)
 return out
for key in ('before','after'):
 d=base/f'h03-bow-mirror-{key}'/'proof-fixed'
 data=json.loads((d/'WALK.json').read_text())
 assert data['uses']==[1,1] and not data['errors']
 rows={}
 trace={}
 for ctx in data['trace']:
  f=ctx['frames'];seat=ctx['seat'];trace[seat]=f
  offsets=[(u['team'],u.get('renderGroup',0),u['artX']-u['worldPx']) for a in f for u in a['rows'] if u.get('artX') is not None and u.get('side')==1]
  s=first(p for a in f for p in a['shots'])
  hits=first(p for a in f for p in a['resolved'])
  assert all(p['resolved']>=p['t1'] and p['damage']>0 for p in hits.values() if not p['fizzle'])
  rows[seat]={'width':ctx['width'],'maxRearOffsetPx':round(max(abs(dx) for _,_,dx in offsets),3),'groupIds':sorted({i for _,i,_ in offsets if i}),'shotCount':len(s),'authorityHits':sum(not p['fizzle'] for p in hits.values())}
 assert rows[1]['authorityHits']>0 and rows[2]['authorityHits']==0
 if key=='before':
  assert rows[2]['groupIds']==[] and rows[2]['maxRearOffsetPx']==0
 else:
  assert len(rows[2]['groupIds'])==2 and rows[2]['maxRearOffsetPx']>15
  a,b=[first(p for f in trace[q] for p in f['shots']) for q in (1,2)]
  matched=[]
  for id in a.keys() & b.keys():
   x,y=a[id],b[id]
   if x['side']!=1 or x['team']==y['team']:continue
   dx=x.get('sourceArt',x['sourceWorld'])-x['sourceWorld'];dy=y.get('sourceArt',y['sourceWorld'])-y['sourceWorld']
   if abs(dx)>15 and abs(dy)>15:
    assert abs(dx+dy)<3
    matched.append({'time':round(id[1],3),'hostOffset':round(dx,3),'peerOffset':round(dy,3),'peerArrowVsWorldPx':round(y['x0']-y['sourceWorld'],3),'peerArrowVsDrawnPx':round(y['x0']-y['sourceArt'],3)})
  assert matched;rows['matchedRearShots']=matched
 res[key]=rows
Path('SONUC.json').write_text(json.dumps(res,indent=2)+'\n')
o=Image.new('RGB',(804,440),'#17212b');draw=ImageDraw.Draw(o)
for i,key in enumerate(('before','after')):
 d=base/f'h03-bow-mirror-{key}'/'proof-fixed'
 names=sorted(d.glob('B-[0-9].png'))
 for j,n in enumerate(names[:2]):
  im=Image.open(n).convert('RGB')
  im=im.crop((135,68,670,244)).resize((392,129))
  x=4+i*401;y=4+j*218
  draw.text((x,y),f'{key.upper()} · 800 px · {n.stem}',fill='#ffda91');o.paste(im,(x,y+22))
o.crop((0,0,804,385)).save('OKCULAR.webp',quality=77)
print(res)
