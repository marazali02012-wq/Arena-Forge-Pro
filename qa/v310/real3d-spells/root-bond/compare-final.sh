#!/usr/bin/env bash
set -euo pipefail
for l in 0 1;do
 L=$l python - <<'PY'
import json,os
from pathlib import Path
l=os.environ['L']; a,b=[json.loads(Path(f'{f}-{l}/result.json').read_text()) for f in ('old','v3')]
hits={r['key']:r for r in b['rows']}
if len(hits)!=len(a['rows']):
 q=json.loads(Path(f'v3-missing-{l}/result.json').read_text())
 assert q['low']==b['low']
 hits.update((x['key'],x) for x in q['rows'])
 oldq=json.loads(Path(f'old-missing-{l}/result.json').read_text())
 assert oldq['low']==a['low'] and {r['key'] for r in oldq['rows']}=={r['key'] for r in q['rows']}
 stock={r['key']:r for r in oldq['rows']}
 a['rows']=[stock.get(x['key'],x) for x in a['rows']]
assert len(hits)==len(a['rows'])==43
b['rows']=[hits[x['key']] for x in a['rows']]
Path(f'v3-complete-{l}.json').write_text(json.dumps(b))
Path(f'old-complete-{l}.json').write_text(json.dumps(a))
PY
 python compare.py "old-complete-$l.json" "v3-complete-$l.json"
done
