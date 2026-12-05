import hashlib,json
from pathlib import Path
b,c=(json.loads(Path(f'{r}/traces.json').read_text()) for r in ['base','try-v2'])
assert len(b)==len(c)==10
def mech(r):return {k:v for k,v in r.items() if k not in ('animation','rig','atlas')}
out=[]
for x,y in zip(b,c):
 assert x['label']==y['label'] and x['init']==y['init'] and x['errors']==y['errors']==[]
 a,z=x['trace'],y['trace']
 assert list(map(mech,a))==list(map(mech,z)),y['label']
 f=z[-1];d=[r for r in z if r['animation']]
 assert all(r['animation'] is None for r in a)
 if y['label'].endswith('normal'):
  assert d and d[0]['t']==f['hit'][0]['time']
  assert d[0]['animation']['progress']==0
  assert z[-1]['animation'] is None
 else:
  assert not d
 out.append(dict(case=y['label'],victim=y['init']['target'],real_hits=f['hit'],hp_delta=y['init']['hp']-f['hp'],profile=d[0]['animation']['kind'] if d else None,rig_draws=f['rig'],atlas_draws=f['atlas'],reaction_ticks=len(d),max_lean_degrees=round(max((abs(r['animation']['lean'])*180/3.14159265 for r in d),default=0),2)))
Path('results.json').write_text(json.dumps(dict(candidate_sha256=hashlib.sha256(Path('candidate-v2.html').read_bytes()).hexdigest(),cases=out),indent=2)+'\n')
print('8 mirrored controlled hits + 2 edge cases: same HP, position, phases and death handling.')
