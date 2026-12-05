from pathlib import Path
import json,sys,math
def load(dir):return json.loads((Path(dir)/'results.json').read_text())
before,after=map(load,sys.argv[1:3]);out=[]
for a,b in zip(before,after):
 assert (a['team'],a['mode'])==(b['team'],b['mode'])
 x,y=a['trace'],b['trace']
 def game(t):return [t[k] for k in ('t','actor','ally','targets','other','hits','event','ward','fallen','errors')]
 assert list(map(game,x))==list(map(game,y)),(a['team'],a['mode'])
 def drift(t):return round(max(abs(r['renderedX']-r['laneX']) for r in t),5),round(max(abs(r['renderY']-r['groundY']) for r in t),5)
 def walk(t):
  v=[]
  for u,w in zip(t,t[1:]):
   if not u['soil'] or not w['soil']:continue
   for i in range(2):
    qa=(u['phaseWalk']+i*.5)%1;qb=(w['phaseWalk']+i*.5)%1
    if qa<=u['sf'] and qb<=w['sf'] and qb>=qa and abs(w['laneX']-u['laneX'])>.1:
     v.append((abs(w['soil'][i][0]-u['soil'][i][0]),w['t']))
  return round(max(k for k,t in v),5),round(max(k for k,t in v if t>=10.48),5),round(max(k for k,t in v if t<10.48),5)
 o={'team':a['team'],'mode':a['mode'],'ticks':len(x),'oldAnchorXY':drift(x),'newAnchorXY':drift(y)}
 if a['mode']=='walk':
  o.update(oldSupportSlip=walk(x),newSupportSlip=walk(y))
  assert o['oldSupportSlip'][2]>1 and o['newSupportSlip'][2]<.1
  assert o['newSupportSlip'][1]<.10
 else:
  assert o['oldAnchorXY'][0]>5 and o['newAnchorXY']==(0,0)
 out.append(o)
print(json.dumps(out,indent=2))
Path('measurements.json').write_text(json.dumps(out,indent=2)+'\n')
