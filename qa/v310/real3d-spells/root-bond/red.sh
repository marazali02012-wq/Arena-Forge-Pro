#!/usr/bin/env bash
set -euo pipefail
python - <<'PY'
from pathlib import Path
p=Path('new-v3.html').read_bytes();a=b"ops:[{k:'discount',a:2}],up:"
assert p.count(a)>=1
Path('red.html').write_bytes(p.replace(a,a.replace(b'a:2',b'a:3')))
PY
if ONLY=ally-1-4-740-preview QUICK=1 NEW=1 node test.cjs red.html red > RED.log 2>&1;then exit 1;fi
grep -F 'AssertionError' RED.log
