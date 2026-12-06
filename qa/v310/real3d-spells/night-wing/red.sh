#!/usr/bin/env bash
set -euo pipefail
python - <<'PY'
from pathlib import Path
b=Path('new.html').read_bytes()
d={'early':(b'afV310EagleHit(ev,cx,o.zone);',b'afV310EagleHit(ev,cx+.08,o.zone);'),
   'miss':(b"if(o.k==='eagle'){const e=ahead()[0];if(!e)return true;",b"if(o.k==='eagle'){const e=ahead()[0];if(!e){afV310EagleHit(ev,.51,0);return true;}"),
   'silent':(b"if(ev.sp?.id!=='al_blades')return;",b"if(ev.sp?.id!=='wrong_spell')return;")}
for name,(x,y) in d.items():assert b.count(x)==1;Path('red-'+name+'.html').write_bytes(b.replace(x,y))
PY
for var in early miss silent;do
 export ONLY=ally-1-4-740-preview; [[ $var != miss ]] || export ONLY=ally-2-7-800-empty
 if NEW=1 node test.cjs "red-$var.html" "red-$var" >"red-$var.log" 2>&1;then echo "not caught $var"; exit 1;fi
 grep -q AssertionError "red-$var.log"
 echo "$var rejected"
done
