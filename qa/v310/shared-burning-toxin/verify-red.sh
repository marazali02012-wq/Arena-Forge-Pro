#!/usr/bin/env bash
set -euo pipefail
python - <<'PY'
from pathlib import Path
p=Path('candidate.html').read_bytes()
tag=b"afV310CinderAtlas.src='data:image/webp;base64,"
a=p.index(tag)+len(tag)
b=p.index(b"';",a)
Path('broken.html').write_bytes(p[:a]+b'aW52YWxpZA=='+p[b:])
PY
ONLY=both BROKEN=1 NEW=1 node test.cjs broken.html broken > BROKEN.log 2>&1
# Deliberately keep a legacy glow on a target that already has the authored M46 effect.
python - <<'PY'
from pathlib import Path
p=Path('candidate.html').read_bytes()
a=b"||(k==='poison'&&afV310M46OwnPoison(u,d))"
assert p.count(a)==1
Path('red-dupe.html').write_bytes(p.replace(a,b'',1))
PY
if ONLY=both NEW=1 node test.cjs red-dupe.html red > RED.log 2>&1; then
 echo 'The duplicate-poison mutant unexpectedly passed' >&2;exit 1
fi
grep -q 'AssertionError' RED.log
