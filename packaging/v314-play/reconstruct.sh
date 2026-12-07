#!/usr/bin/env bash
set -euo pipefail
work="${1:?absolute QA folder}"
bash qa/arena-outline-cache/reconstruct.sh "$work"
install -m644 "$work/outline.html" app/src/main/assets/www/index.html
python3 tools/set-version.py 314
python3 tools/set-version.py 314 --check
python3 - "$work/outline.html" app/src/main/assets/www/index.html <<'PY'
import hashlib,re,sys
from pathlib import Path
before,after=map(lambda p:Path(p).read_bytes(),sys.argv[1:])
assert hashlib.sha256(before).hexdigest()=="080766af18f6946d2aa83358166610a353776f6d0f97cfd69b9f4d3eb6b2c27d"
want=before
for a,b in ((b'content="v3.60.313"',b'content="v3.60.314"'),(b'<title>Arena Forge Pro v3.60.313</title>',b'<title>Arena Forge Pro v3.60.314</title>')):
 assert want.count(a)==1,a
 want=want.replace(a,b,1)
assert want==after,"Version bump unexpectedly changed game source"
assert b'window.afNativeBattleQA=' not in after
print(hashlib.sha256(after).hexdigest())
PY
