from pathlib import Path
import sys,json
d=Path(sys.argv[1]);r=json.loads((d/'results.json').read_text())
rows=[]
for a,b in zip(r['base'],r['candidate'],strict=True):
    t=b['trace'];hits=[]; frames=[]
    for j,event in enumerate(t[-1]['events']):
        v=[(s['t'],k) for s in t for k in s['paint'] if k['row']==j]
        assert len(v)>=3 and abs(v[0][0]-event['t'])<.0001 and len({(k['x'],k['y']) for _,k in v})==1
        frames.append([k['frame'] for _,k in v])
    assert len(frames)==2
    rows.append(dict(case=b['label'].removeprefix('candidate-'),steps=len(t),frames=frames,
        skillDamage=[x['before']-x['after'] for x in t[-1]['hits'] if x['kind']=='skill'],
        basicDamage=[x['before']-x['after'] for x in t[-1]['hits'] if x['kind']=='basic'],
        contactGap=round(t[-1]['events'][1]['t']-t[-1]['events'][0]['t'],3)))
assert (d/'base-repeat.json').read_bytes()==(d/'candidate-repeat.json').read_bytes()
negative=[]
for n in json.loads((d/'candidate-negative.json').read_text()):
    t=n['trace']; negative.append({'case':n['mode'],'steps':len(t),'rendered':sum(len(x['paint']) for x in t),'hp':t[-1]['hp']})
print(json.dumps(dict(cases=rows,negative=negative,repeatSoloUnchanged=True,stepsPerVariant=sum(len(x['trace']) for x in r['candidate'])+360+860),indent=2))
