#!/usr/bin/env bash
set -euo pipefail
python - <<'PY'
from pathlib import Path
b=Path('new.html').read_bytes();k=b"ops:[{k:'iceSpears',a:20,n:3}]"
assert b.count(k)==1
Path('red.html').write_bytes(b.replace(k,k.replace(b'n:3',b'n:2')))
PY
if ONLY=ally-1-4-740-preview NEW=1 node test.cjs red.html red >RED.log 2>&1;then exit 1;fi
grep -F 'AssertionError' RED.log
