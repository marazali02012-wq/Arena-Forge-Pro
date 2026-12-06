#!/usr/bin/env bash
set -euo pipefail
python - <<'PY'
from pathlib import Path
b=Path('new.html').read_bytes()
d={'silent':(b'afV310EchoBirth(s,e,u);',b'void 0;'),
   'wrong-lane':(b'push({ref,lane:u.lane,x:u.x,t:elapsed,mode:1,u})',b'push({ref,lane:(u.lane+1)%3,x:u.x,t:elapsed,mode:1,u})'),
   'fake':(b'?.095:.905,t:elapsed,mode:0,u:null',b'?.095:.905,t:elapsed,mode:1,u:null')}
for name,(x,y) in d.items():assert b.count(x)==1;Path('red-'+name+'.html').write_bytes(b.replace(x,y))
PY
for var in silent wrong-lane fake;do
 if ONLY=ally-1-4-740-preview NEW=1 node test.cjs "red-$var.html" "red-$var" >"red-$var.log" 2>&1;then echo "not caught $var"; exit 1;fi
 grep -q AssertionError "red-$var.log"
 echo "$var rejected"
done
