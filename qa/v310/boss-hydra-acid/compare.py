from pathlib import Path
import json,sys
runs=[]
for name in ('normal','low'):
 a,b=[json.loads((Path(f'{v}-{name}')/'matrix.json').read_text()) for v in ('base','new')]
 assert len(a)==len(b)==17
 for x,y in zip(a,b):
  assert all(x[k]==y[k] for k in ('arena','lane','mode','width'))
  assert {k:v for k,v in x['pre'].items() if k!='atlas'}=={k:v for k,v in y['pre'].items() if k!='atlas'}
  assert len(x['trace'])==len(y['trace'])==115
  max_projected_y=0
  for f,g in zip(x['trace'],y['trace']):
   keys=set(f)-{'green','acid','pt'}
   assert all(f[k]==g[k] for k in keys),(x['mode'],f,g)
   if f['pt']!=g['pt']:
    px,py=f['pt'],g['pt']
    assert px is not None and py is not None and px[::2]==py[::2]
    max_projected_y=max(max_projected_y,abs(px[1]-py[1]))
    assert max_projected_y<=.75,(x['mode'],px,py)
   if x['mode'] in ('single','fury','crowd','healing'):
    assert g['green']==0 and f['green']==2*g['acid'],(x['mode'],f,g)
   else:
    assert f['green']==g['green'] and g['acid']==0
  runs.append({k:x[k] for k in ('arena','lane','mode','width')}|{'quality':name,'frames':115,'maxProjectedYPx':max_projected_y,
    'maxDose':max(fr['hidra'] for fr in y['trace']),'activeDraws':sum(fr['acid'] for fr in y['trace']),
    'hp':y['trace'][-1]['hp'],'portal':y['trace'][-1]['pv'],'heal':next((fr['heal'] for fr in y['trace'] if fr['heal']),None)})
print(json.dumps({'pairedCases':len(runs),'motorSteps':len(runs)*115,'rows':runs},indent=2))
