#!/usr/bin/env bash
set -euo pipefail
work="${1:?absolute QA folder}"
bash qa/arena-outline-cache/reconstruct.sh "$work"
python3 qa/arena-static-bounds/apply.py "$work/outline.html" qa/arena-static-bounds/catalog.json "$work/static-bounds.html"
python3 qa/arena-software-gl-guard/apply.py "$work/static-bounds.html" "$work/gl-guard.html"
g="$(python3 qa/arena-legacy-home-v2/apply.py "$work/gl-guard.html" "$work/legacy-home.html")"
test "$g" = 12f2e25129c887c684d8fd5de0bd23fe2ff74d0afa506973efb77b02300efc7c
install -m644 "$work/legacy-home.html" app/src/main/assets/www/index.html
python3 tools/set-version.py 315
python3 tools/set-version.py 315 --check
python3 - "$work/legacy-home.html" app/src/main/assets/www/index.html <<'PY'
import hashlib,re,sys
from pathlib import Path
before,after=map(lambda p:Path(p).read_bytes(),sys.argv[1:])
assert hashlib.sha256(before).hexdigest()=="12f2e25129c887c684d8fd5de0bd23fe2ff74d0afa506973efb77b02300efc7c"
want=before
for a,b in ((b'content="v3.60.313"',b'content="v3.60.315"'),(b'<title>Arena Forge Pro v3.60.313</title>',b'<title>Arena Forge Pro v3.60.315</title>')):
 assert want.count(a)==1,a
 want=want.replace(a,b,1)
assert want==after,"Version bump unexpectedly changed game source"
assert b'window.afNativeBattleQA=' not in after
print(hashlib.sha256(after).hexdigest())
PY
