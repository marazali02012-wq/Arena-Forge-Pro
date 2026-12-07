import json,sys
from pathlib import Path
a,b,out=map(Path,sys.argv[1:4])
def read(d,n):return json.loads((d/n).read_text())
def stripped(t):
 return [{k:v for k,v in x.items() if k not in ('paint','vis')} for x in t]
r=[]
for a1,b1 in zip(read(a,'results.json'),read(b,'results.json'),strict=True):
 assert a1['label']==b1['label'] and a1['init']==b1['init'] and not a1['errors'] and not b1['errors']
 t,z=a1['trace'],b1['trace']
 assert stripped(t)==stripped(z),a1['label']
 assert all(not x['paint'] for x in t),a1['label']
 frames={f for x in z for f in x['paint']}
 assert len(frames)>=6 and all(0<=f<=15 for f in frames),(a1['label'],frames)
 assert z[-1]['basic'] and z[-1]['hits'], a1['label']
 assert not any(x['paint'] and x['phase'] for x in z),a1['label']+' special animation overridden'
 r.append({'case':b1['label'],'ticks':len(z),'distinctNormalFrames':len(frames),'normalHits':len(z[-1]['basic']),'specialHits':len(z[-1]['hits'])})
assert len(r)==8
neg=[]
for a1,b1 in zip(read(a,'negative.json'),read(b,'negative.json'),strict=True):
 assert a1['mode']==b1['mode'] and stripped(a1['trace'])==stripped(b1['trace']),a1['mode']
 neg.append(b1['mode'])
assert len(neg)==3
out.write_text(json.dumps({'cases':r,'negativeParity':neg},indent=2))
print(json.dumps({'cases':r,'negativeParity':neg}))
