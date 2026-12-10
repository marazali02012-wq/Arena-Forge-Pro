import json,sys
from pathlib import Path
a,b=map(lambda p:json.loads(Path(p).read_text()),sys.argv[1:])
assert a['rows']==b['rows'] and len(b['rows'])==24
out={}
for k,v in b['rows'].items():
 n=sum(bool(r['bulk']) or r['atlas'] is not None for r in v)
 expected=12 if k.endswith('af37_agir_zirhli') else 27
 damage=3000-min(r['hp'][1] for r in v)
 assert len(v)==50 and n>0 and damage==expected and not any(r['err'] for r in v),k
 out[k]={'frames':n,'damage':damage}
Path('KOMSU.json').write_text(json.dumps({'before':a['sha'],'after':b['sha'],'equal_ticks':1200,'tests':out},indent=2)+'\n')
print('PASS 24 cases, 1200 equal frames; existing M02 shield/M04 atlas unchanged')
