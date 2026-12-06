#!/usr/bin/env bash
set -euo pipefail
python - <<'PY'
from pathlib import Path
s=Path('new.html').read_bytes()
a=b"ops:[{k:'shield',a:45,dur:8}],up:[{lv:4,t:"
assert s.count(a)==1
Path('red.html').write_bytes(s.replace(a,a.replace(b'a:45',b'a:46'),1))
PY
if env ONLY=ally-1-1-740-preview QUICK=1 NEW=1 node test.cjs red.html red-output >RED.log 2>&1; then
 echo 'Expected the comparison to reject altered shield strength' >&2; exit 1
fi
grep -F 'AssertionError' RED.log
grep -F '+   46' RED.log || grep -F '[ 46,' RED.log
