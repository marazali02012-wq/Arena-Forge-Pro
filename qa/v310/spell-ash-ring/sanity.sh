#!/bin/sh
set -eu
mkdir -p sanity
python - <<'PY'
from pathlib import Path
import re
b=Path('new.html').read_bytes()
mark=b"if(sp.id==='ru_wall')afV310WallZones.add(side.zones[side.zones.length-1]);"
assert b.count(mark)==1
Path('sanity/no-mark.html').write_bytes(b.replace(mark,b''))
b,n=re.subn(rb"(afV310WallAtlas.src='data:image/webp;base64,)[A-Za-z0-9+/=]+(';)",rb"\g<1>AAAA\2",b)
assert n==1
Path('sanity/broken.html').write_bytes(b)
PY
if NEW=1 ONLY=ally-0-1 node test.cjs sanity/no-mark.html sanity/no-mark >RED.log 2>&1; then echo "RED not caught"; exit 1; fi
grep -m1 '"stamps":0' RED.log
NEW=1 BROKEN=1 ONLY=ally-0-1 node test.cjs sanity/broken.html sanity/broken >BROKEN.log 2>&1
