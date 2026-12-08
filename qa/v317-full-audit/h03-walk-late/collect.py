from pathlib import Path
from PIL import Image,ImageDraw
import json
d=Path.cwd()
out=Image.new('RGB',(900,468),'#14212d');draw=ImageDraw.Draw(out)
all_metrics={}
for row,w in enumerate((740,800)):
 rows=[]; history=[]
 for k in ('old','new'):
  p=Path(f'lag-{k}-{w}')
  i=json.loads((p/'stop.json').read_text())['at']
  full=json.loads((p/'clip.json').read_text());samples=full[i:]
  assert len(samples)==14 and all(abs(s['x']-samples[0]['x'])<1e-7 for s in samples)
  ground=[max(x['feet'][j][1] for x in samples[-3:]) for j in (0,1)]
  drift=sum(abs(x['feet'][j][0]-y['feet'][j][0]) for x,y in zip(samples,samples[1:]) for j in (0,1) if min(x['feet'][j][1],y['feet'][j][1])>=ground[j]-.8)
  lifts=[sum(x['feet'][j][1]<ground[j]-.8 for x in samples) for j in (0,1)]
  assert all(max(x['feet'][j][1]-ground[j] for j in (0,1))>=-.8 for x in samples)
  rows.append({'groundDriftPx':round(drift,4),'liftSamples':lifts,'frames':len(samples),'stopFrame':i})
  history.append((full[:i],samples))
  r=2*row+(['old','new'].index(k));y=r*117
  for col,frame in enumerate((0,1,3,5,6,8)):
   sample=samples[frame+1];x0=sample['vis']['x'];y0=sample['vis']['y']
   im=Image.open(p/f'{frame:02}.jpg').crop((x0-30,y0-36,x0+30,y0+9)).resize((138,94))
   x=col*150;draw.text((x+3,y+3),f'{w} · {k.upper()} · {frame+1}',fill='#ffda94');out.paste(im,(x+4,y+20))
 assert all(l>=3 for l in rows[1]['liftSamples'])
 assert rows[1]['groundDriftPx']<=.1
 if w==800:assert rows[0]['groundDriftPx']>10
 keys='phase enemyStun effects quake t hp enemyHp x enemyX facing hits feet'.split()
 assert all(all(a[k]==b[k] for k in keys) for a,b in zip(history[0][0],history[1][0]))
 all_metrics[str(w)]=rows
def online(dirname):
 r=json.loads((d.parent/dirname/'proof-fixed/WALK.json').read_text())
 assert r['uses']==[1,1] and not r['errors']
 q={}
 for a in r['trace']:
  stats={}
  for team in ('ally','enemy'):
   frames={}
   for f in a['frames']:
    if len(f['rows'])!=2:continue
    u=next(x for x in f['rows'] if x['team']==team);v=next(x for x in f['rows'] if x is not u)
    if abs(u['x']-v['x'])<.19:frames[f['t']]=u
   rows=sorted(frames.items())
   i=next(i for i,(t,u) in enumerate(rows) if i and abs(u['x']-rows[i-1][1]['x'])<1e-7 and any(t1-t>.85 for t1,v in rows[i:] if abs(v['x']-u['x'])<1e-7))
   t=rows[i][0];p=[(t1,v) for t1,v in rows[i:] if t1-t<1.1 and abs(v['x']-rows[i][1]['x'])<1e-7]
   g=[max(v['feet'][k][1] for _,v in p[-3:]) for k in range(2)]
   drift=sum(abs(v['feet'][k][0]-u['feet'][k][0]) for (_,u),(_,v) in zip(p,p[1:]) for k in range(2) if min(v['feet'][k][1],u['feet'][k][1])>=g[k]-.8)
   assert max(x['hits'] for x in frames.values())>0
   stats[team]={'samples':len(p),'stop':round(t,3),'driftPx':round(drift,3),'maxHits':max(x['hits'] for x in frames.values())}
  q[str(a['width'])]=stats
 return q
old,new=map(online,('h03-walk-live','h03-walk-late'))
assert all(v['driftPx']<=.2 for w in new.values() for v in w.values())
assert all(v['driftPx']>=8 for v in old['740'].values())
Path('SONUC.json').write_text(json.dumps({'controlled160ms':all_metrics,'localOld':old,'localNew':new},indent=2)+'\n')
out.save('AYAK.webp',quality=78)
print('PASS',old,new,all_metrics)
