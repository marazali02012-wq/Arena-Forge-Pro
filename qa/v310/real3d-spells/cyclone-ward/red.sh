#!/usr/bin/env bash
set -euo pipefail
python - <<'PY'
from pathlib import Path
p=Path('new-v4.html').read_bytes()
a=b"ops:[{k:'divine',pct:.5,dur:8}]"
assert p.count(a)==1
Path('red.html').write_bytes(p.replace(a,a.replace(b'pct:.5',b'pct:.4')))
PY
if ONLY=ally-1-4-740-preview QUICK=1 NEW=1 node test.cjs red.html red >RED.log 2>&1; then
 echo 'Expected native damage reduction mutation to fail' >&2;exit 1
fi
grep -F 'AssertionError' RED.log
grep -F 'pct: 0.4' RED.log
