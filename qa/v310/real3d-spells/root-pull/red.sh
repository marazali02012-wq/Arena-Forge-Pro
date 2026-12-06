#!/usr/bin/env bash
set -euo pipefail
python - <<'PY'
from pathlib import Path
p=Path('new.html').read_bytes();a=b'const from=e.x;e.x=ev.x+(e.x-ev.x)*.25;'
assert p.count(a)==1
Path('red.html').write_bytes(p.replace(a,a.replace(b'*.25',b'*.55')))
PY
if ONLY=ally-1-4-740-preview QUICK=1 NEW=1 node test.cjs red.html red >RED.log 2>&1;then exit 1;fi
grep -F 'AssertionError' RED.log
