#!/usr/bin/env bash
set -euo pipefail
python - <<'PY'
from pathlib import Path
b=Path('new-v2.html').read_bytes();k=b"ops:[{k:'barrier',type:'guardian',hp:1.2,life:14,n:1,boom:{a:30,r:.1}}]"
assert b.count(k)==1
Path('red.html').write_bytes(b.replace(k,k.replace(b'life:14',b'life:12')))
PY
if ONLY=ally-1-4-740-preview NEW=1 node test-v2.cjs red.html red >RED.log 2>&1;then exit 1;fi
grep -F 'AssertionError' RED.log
