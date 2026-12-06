#!/usr/bin/env bash
set -euo pipefail
python - <<'PY'
from pathlib import Path
b=Path('candidate.html').read_bytes();k=b"ops:[{k:'freeze',dur:2.5},{k:'vuln',pct:.5,dur:2.5}]"
assert b.count(k)==1
Path('red.html').write_bytes(b.replace(k,k.replace(b'dur:2.5',b'dur:1.5',1)))
PY
if ONLY=ally-1-1-740-preview NEW=1 node test.cjs red.html red >RED.log 2>&1;then exit 1;fi
grep -F 'AssertionError' RED.log
