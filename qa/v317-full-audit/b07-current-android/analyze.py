import json,sys
from pathlib import Path
import importlib.util
p=Path(sys.argv[1])
r=json.loads((p/'MATCHES.json').read_text())
# Feed the shared arithmetic explicitly with a semantic adapter for this
# separate result-screen protocol, keeping the public evidence labels true.
mod=Path('qa/v317-full-audit/b07-android-meminfo/series.py')
spec=importlib.util.spec_from_file_location('series',mod)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
assert [x['round'] for x in r['rows']]==list(range(1,11))
raw=[]
for x in r['metrics']:
  d=json.loads(Path(x['path']).read_text())
  assert d['phase']==x['phase'] and d['match']==x['n']
  raw.append(d)
assert [x['phase'] for x in raw]==['home-cold']+['result']*10+['result-idle']
aliases={'result':'home-return','result-idle':'home-idle'}
q=m.analyze([{**d,'phase':aliases.get(d['phase'],d['phase'])} for d in raw])
names={'early_home_median':'early_result_median','late_home_median':'late_result_median','home_10':'result_10','home_10_idle':'result_10_idle','idle_minus_home_10':'idle_minus_result_10'}
q['metrics']={k:{names.get(f,f):v for f,v in d.items()} if d else None for k,d in q['metrics'].items()}
q['protocol']='cold-home boot then ten result screens, not home-return'
from renderer import aggregate
renderers=[x.get('renderer') for x in r['metrics']]
q['renderer_pair']=aggregate(raw,[x if x and x.get('pid') else None for x in renderers])
print(json.dumps(q,indent=2))
if not q['renderer_pair']['comparable']:
  sys.exit('measurement incomplete: exact renderer not attributed at every point')
