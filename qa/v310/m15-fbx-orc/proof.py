import json,math
from pathlib import Path
act=json.loads(Path('results.json').read_text())
root=Path('.')
ms=[]
for name in ('final','final-normal','final-range','final-stun','final-behind','final-immune','final-blocked','final-shield','final-lite'):
 f=root/name/'results.json'
 for c in json.loads(f.read_text()):
  for t in c['trace']:
   if t['ends'] is None:continue
   a,b=t['ends']
   ms.append(abs(math.dist(a,b)/t['scale']-math.hypot(215-184,146-148)))
assert len(ms)>100
assert max(ms)<1e-4  # Canvas pose matrices use Float32
act['rigidity']={**json.loads(Path('atlas-proof.json').read_text()),'measuredTicks':len(ms),'maxLengthErrorSpritePixels':max(ms)}
e=[Path(x,'results.json').read_bytes() for x in ('before-entry','final-entry')]
assert e[0]==e[1]
v=json.loads(e[0]);act['entryIdleGrave']={'pairedScenarios':len(v),'pairedTicks':sum(len(x['trace']) for x in v),'paintCallsAndEngineStateByteEqual':True}
m=json.loads(Path('m14-smoke/results.json').read_text())
assert len(m)==2
prev=json.loads(Path('../arena-m14/after/results.json').read_text())
keys=('hp','dhp','tx','tcd','dr','incoming','t','x','p','prog','lane','normal','hits','events','errors','counter','reduction')
for q in m:
    old=next(z for z in prev if z['label']==q['label'])
    assert len(old['trace'])==len(q['trace'])
    assert all(x[k]==y[k] for x,y in zip(old['trace'],q['trace']) for k in keys),q['label']
act['m14Smoke']={'pairedCases':len(m),'ticks':sum(len(q['trace']) for q in m),'pairedMechanicsEqual':True}
Path('results-proof.json').write_text(json.dumps(act,indent=2)+'\n')
