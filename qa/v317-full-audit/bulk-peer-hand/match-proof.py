from pathlib import Path
import sys,json
m=Path(sys.argv[1]);z=json.loads((m/'result.json').read_text());v=json.loads((m/'metrics.json').read_text())
assert z['sha256']=='30fca53e5116e1d2bc4aa911f847cad3ccbbb41f37d1b0cb2729fbff2cfe8c2d'
assert z['mode']=='dark' and z['main_lane']==1 and not z['errors']
assert min(z['drag_attempts'])>5 and all(u['lanes'][1]>0 and not u['hud'] for u in v)
assert all(a['settled']==1 and a['resultApplied'] and not a['conceded'] for a in z['result'])
assert all(x['final']==z['result'][0]['final'] for x in z['result'])
actual={a['seat']:dict(result=a['consensus'],reason=a['reason'],kupa=a['trophies'],rewarded=a['settled']) for a in z['result']}
def loc(i):return next(j for j,a in enumerate(z['result']) if a['seat']==i)
for i,key in [(1,'host'),(2,'peer')]:
 j=loc(i);actual[i].update(width=740 if j==0 else 800,drag_attempts=z['drag_attempts'][i-1],peak=v[j]['peak'],damage_draws=v[j]['damage'],hud=v[j]['hud'])
Path('TAM-MAC.json').write_text(json.dumps(dict(sha=z['sha256'],mode='dark',natural_end=True,elapsed_wall=z['real_seconds'],seats=actual),indent=2)+'\n')
