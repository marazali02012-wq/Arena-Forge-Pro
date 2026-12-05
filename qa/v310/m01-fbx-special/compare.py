from pathlib import Path
import json,sys
a,b,c,d=map(Path,sys.argv[1:])
def load(p,f):return json.loads((p/f).read_text())
old,new=load(a,'results.json')['base'],load(b,'results.json')['candidate']
def mech(row):return {k:v for k,v in row.items() if k not in ('paint','mesh')}
def parity(old,new,geometry=True):
 assert len(old)==len(new)
 report=[]
 for x,y in zip(old,new):
  name=x.get('label',x.get('mode'))
  assert x.get('init')==y.get('init') and not x['errors'] and not y['errors'],name
  assert [mech(r) for r in x['trace']]==[mech(r) for r in y['trace']],name
  assert all(r['goldStrokes']==0 and r['errors']==0 for r in y['trace']),name
  hits=y['trace'][-1]['events']
  rows=[]
  for i,e in enumerate(hits[:2]):
   chart=[r for r in y['trace'] if any(m['row']==i for m in r['mesh'])]
   bchart=[r for r in x['trace'] if any(m['row']==i for m in r['paint'])]
   if geometry and x.get('mode') not in ('kill',) and bchart:
    assert len(chart)==len(bchart) and abs(chart[0]['t']-e['t'])<.041,name
    assert all(all(p['alpha']>0 and p['dir']==(-1 if 'enemy' in name else 1) for p in r['mesh'] if p['row']==i) for r in chart),name
    assert all(abs(m['x']-next(p['x'] for p in br['paint'] if p['row']==i))<.001 and abs(m['y']-next(p['y'] for p in br['paint'] if p['row']==i))<.001
       for nr,br in zip(chart,bchart) for m in nr['mesh'] if m['row']==i),name
    assert len({str(r['mesh'][0]['path']) for r in chart})>1,name
   if not geometry:
    assert [v['paint'] for v in x['trace']]==[v['paint'] for v in y['trace']] and not chart,name
   rows.append({'row':i,'first':chart[0]['t'] if chart else None,'frames':len(chart),
                'minFaces':min((sum(m['row']==i for m in r['mesh']) for r in chart),default=0),
                'maxFaces':max((sum(m['row']==i for m in r['mesh']) for r in chart),default=0)})
  if x.get('mode')=='cancel':assert not hits and all(not r['mesh'] for r in y['trace']),name
  report.append({'case':name,'ticks':len(x['trace']),'rows':rows,
                 'specialHits':[t['before']-t['after'] for t in y['trace'][-1]['hits'] if t['kind']=='skill'],'events':[r['t'] for r in hits]})
 return report
rx=parity(old,new); assert len(rx)==8 and all(r['specialHits']==[6,4] and r['events'][1]-r['events'][0]>.119 for r in rx)
neg=parity(load(a,'base-negative.json'),load(b,'candidate-negative.json'))
assert [x['specialHits']for x in neg]==[[1],[0,0],[]],neg
lo=parity(load(c,'results.json')['base'],load(d,'results.json')['candidate'],False)
r=load(a,'base-repeat.json');s=load(b,'candidate-repeat.json')
assert r==s and r[0]['starts'] and not r[1]['starts']
print(json.dumps({'normal':rx,'negative':neg,'reduced':lo,'repeatAndSolo':r},indent=2))
