#!/usr/bin/env bash
set -euo pipefail
for l in 0 1; do
 L=$l python - <<'PY'
import json,os
from pathlib import Path
l=os.environ['L']
p=Path(f'old-{l}/result.json');q=Path(f'fix-old-{l}/result.json')
z=json.loads(p.read_text())
if len(z['rows'])==31:
 f=json.loads(q.read_text())
 assert z['low']==f['low'] and len(f['rows'])==1
 z['rows']+=f['rows']
assert len(z['rows'])==32 and z['rows'][-1]['key'].endswith('-destroy')
Path(f'old-complete-{l}.json').write_text(json.dumps(z))
PY
 L=$l python - <<'PY2'
import json,os
from pathlib import Path
l=os.environ['L']; p=Path(f'v4-{l}/result.json');q=Path(f'fix-v4-{l}/result.json')
z=json.loads(p.read_text())
if q.exists():
 f=json.loads(q.read_text());assert len(f['rows'])==1 and f['rows'][0]['key'].endswith('-destroy')
 z['rows']=z['rows'][:31]+f['rows']
Path(f'v4-complete-{l}.json').write_text(json.dumps(z))
PY2
 python compare.py "old-complete-$l.json" "v4-complete-$l.json"
done
