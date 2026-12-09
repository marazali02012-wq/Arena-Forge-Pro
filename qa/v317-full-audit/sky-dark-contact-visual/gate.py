import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text())
assert len(d['rows'])==4 and not d['errors']
for r in d['rows']:
 if r['start']['mode']!='sky': continue
 hit=r['normal'][0]['t']
 s=min(r['poseSample'],key=lambda s:abs(s['elapsed']-hit))
 assert -28<=s["shift"]<=-14,(r['width'],s['shift'],"normal contact leaves a minimum small-character draw gap")
