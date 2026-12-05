from pathlib import Path
import math,json,sys
from PIL import Image
root=Path(sys.argv[1])
def load(name):return json.loads((root/name/'results.json').read_text())
m=[]
measure=[0.,0.]
maxs=[math.hypot(138-92,203-178),math.hypot(165-156,208-175)]
art=None
for kind in ('','-normal','-behind','-escape','-break','-lite'):
 a,b=load('before'+kind),load('after'+kind)
 n=16 if not kind else 8 if kind=='-normal' else 6
 assert len(a)==len(b)==n,kind
 d=dict(variant=kind[1:] or 'normal shield duration',pairs=n,ticks=0,shieldFrames=0,normalHits=0,ribFrames=0,steelFrames=0,oldLabelOverlap=0,newLabelOverlap=0)
 for x,y in zip(a,b):
  assert x['label']==y['label'] and len(x['trace'])==len(y['trace'])
  for u,v in zip(x['trace'],y['trace']):
   for k in ('byId','hp','absorb','wardUntil','incoming','foeX','altX','t','x','p','prog','mark','until','lane','normal','hits','events','errors'):
    assert u[k]==v[k],(kind,x['label'],k,u[k],v[k])
   assert len(v['rig'])==len(v['ends'])==2
   if art is None:art=v['rig']
   else: assert v['rig']==art
   for i,ends in enumerate(v['ends']):
    err=abs(math.dist(*ends)/v['scale']-maxs[i]);assert err<1e-4,(kind,i,err)
    measure[i]=max(measure[i],err)
   d['ticks']+=1
   d['shieldFrames']+=v['absorb']>0
   d['ribFrames']+=sum(f[5] is True for f in v['rendered'])
   d['steelFrames']+=sum(f[5] is False for f in v['rendered'])
   d['oldLabelOverlap']+=bool(u['overlap'] or u['titleClash'])
   d['newLabelOverlap']+=bool(v['overlap'] or v['titleClash'])
  d['normalHits']+=len(y['trace'][-1]['normal'])
 if kind in ('-behind','-escape','-lite'):assert d['ribFrames']==d['steelFrames']==0,kind
 assert d['newLabelOverlap']<=d['oldLabelOverlap'],d
 m.append(d)
a,b=(Image.open(f).convert('RGBA') for f in (Path('atlas/spear.png'),root/'atlas-final/spear.png'))
assert a.size==b.size==(512,256)
pixels=[0,0];hidden=0
for y in range(256):
 for x in range(256):
  u,v,w=a.getpixel((x,y)),b.getpixel((x,y)),b.getpixel((x+256,y))
  assert a.getpixel((x+256,y))[3]==0
  if w[3]:
   assert w==u
   pixels[int(x>=146)]+=1
   if v[3]:
    assert x<=126
    hidden+=1
  else:assert u==v or u[3]==v[3]==0
assert pixels==art
p=dict(matrix=m,totalPairs=sum(x['pairs'] for x in m),totalTickPairs=sum(x['ticks'] for x in m),originalSwordAndShieldRGBA=pixels,hiddenPixelsReconstructedBehindSword=hidden,otherVisibleSpritePixelsChanged=0,maxRigidEndpointDistanceErrorSpritePixels=measure)
entry=[root/(k+'-entry')/'results.json' for k in ('before','after')]
if all(f.exists() for f in entry):
 E,F=[json.loads(f.read_text()) for f in entry]
 assert len(E)==len(F)==6
 max_drift=0;graveticks=0;spawn=0
 for x,y in zip(E,F):
  assert {k:v for k,v in x.items() if k!='trace'}=={k:v for k,v in y.items() if k!='trace'}
  for u,v in zip(x['trace'],y['trace']):
   assert {k:q for k,q in u.items() if k!='visuals'}=={k:q for k,q in v.items() if k!='visuals'}
   assert len(u['visuals'])==len(v['visuals'])
   for a,b in zip(u['visuals'],v['visuals']):
    if a['key'] in ('summon_circle','summon_circle_red'):
     assert {k:q for k,q in a.items() if k!='y'}=={k:q for k,q in b.items() if k!='y'}
     drift=abs(a['y']-b['y'])
     assert drift<=6,drift
     max_drift=max(max_drift,drift);spawn+=1
    else:
     assert a==b
     graveticks+=a['key']=='grave'
 p['entryIdleGrave']={'pairs':len(E),'ticks':sum(len(z['trace']) for z in E),'engineStateEqual':True,'gravePaintCallsEqual':graveticks,'spawnPaintCalls':spawn,'maxSpawnAnchorDeltaBackingPixels':max_drift}
prev=root/'m16-regression'/'results.json'
if prev.exists():
 e=json.loads(prev.read_text());old=json.loads(Path('../arena-m16/after-death/results.json').read_text())
 assert len(e)==1
 k=e[0]
 q=next(y for y in old if (y['w'],y['team'],y['lane'],y['kind'])==(k['w'],k['team'],k['lane'],k['kind']))
 keys=('t','hits','fx','units','fallen','hidden','hasArt','stealth','first','alive','errors')
 assert all(a[z]==b[z] for a,b in zip(k['trace'],q['trace']) for z in keys)
 p['m16DeathRegression']={'pairs':len(e),'ticks':len(k['trace']),'mechanicsEqual':True}
Path('results-proof.json').write_text(json.dumps(p,indent=2)+'\n')
print(json.dumps(p))
