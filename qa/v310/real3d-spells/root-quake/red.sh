#!/usr/bin/env bash
set -euo pipefail
python - <<'PY'
from pathlib import Path
p=Path('new.html').read_bytes();a=b"ops:[{k:'dmg',a:18,hits:3,gap:.5}]"
assert p.count(a)==1
Path('red.html').write_bytes(p.replace(a,a.replace(b'hits:3',b'hits:2')))
PY
if ONLY=ally-1-1-740-preview NEW=1 node test.cjs red.html red >RED.log 2>&1;then exit 1;fi
grep -F 'AssertionError' RED.log
