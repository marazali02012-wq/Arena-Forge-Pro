#!/usr/bin/env bash
set -euo pipefail
python - <<'PY'
from pathlib import Path
b=Path('new.html').read_bytes()
d={'silent':(b"if(ev.sp?.id!=='al_drain')return;",b"if(ev.sp?.id!=='wrong_spell')return;"),
   'anchor':(b"put(1,ev,r.x,t,",b"put(1,ev,r.x+.09,t,"),
   'ghost':(b"else if(e.x!==from)afV310HornRecord(ev,e,4,from);",b"else afV310HornRecord(ev,e,4,e.x===from?from-.05:from);")}
for name,(x,y) in d.items():assert b.count(x)==1;Path('red-'+name+'.html').write_bytes(b.replace(x,y))
PY
for var in silent anchor ghost;do
 export ONLY=ally-1-4-740-preview; [[ $var != ghost ]] || export ONLY=ally-0-7-740-edge
 if NEW=1 node test.cjs "red-$var.html" "red-$var" >"red-$var.log" 2>&1;then echo "not caught $var"; exit 1;fi
 grep -q AssertionError "red-$var.log"
 echo "$var rejected"
done
