#!/usr/bin/env bash
set -euo pipefail
python - <<'PY'
from pathlib import Path
b=Path('new.html').read_bytes()
k=b"ops:[{k:'stun',dur:1.1}],up:[{lv:4,t:'"
assert b.count(k)==1
Path('red.html').write_bytes(b.replace(k,k.replace(b'dur:1.1',b'dur:.4')))
PY
if ONLY=ally-1-4-740-preview NEW=1 node test.cjs red.html red >RED.log 2>&1;then exit 1;fi
grep -F 'AssertionError' RED.log
