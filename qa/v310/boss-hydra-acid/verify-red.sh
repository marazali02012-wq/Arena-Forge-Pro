#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
html=$(realpath "$1"); work=$(realpath -m "$2"); mkdir -p "$work"; cd "$work"
python - "$html" <<'PY'
import sys
from pathlib import Path
s=Path(sys.argv[1]).read_bytes()
a=b'if(newDose&&newDose!==oldDose)afV310HydraDose.add(newDose);'
assert s.count(a)==1
Path('no-mark.html').write_bytes(s.replace(a,b''))
x=b"afV310HydraAtlas.src='data:image/webp;base64,"
i=s.index(x)+len(x); stop=s.index(b"';",i)
Path('broken.html').write_bytes(s[:i]+b'YQ=='+s[stop:])
PY
set +e
ONLY=single NEW=1 node "$here/test.cjs" no-mark.html red > RED.log 2>&1
rc=$?
set -e
[[ "$rc" -eq 1 ]]
grep -q 'authored?f.acid:f.green' RED.log
ONLY=single NEW=1 BROKEN=1 node "$here/test.cjs" broken.html broken > BROKEN.log 2>&1
