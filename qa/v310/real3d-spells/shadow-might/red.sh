#!/usr/bin/env bash
set -euo pipefail
export CAND="${CAND:-new.html}"
python - <<'PY'
import os
from pathlib import Path
b=Path(os.environ['CAND']).read_bytes()
m={
  'missing':(b"if(sp.id==='al_dark')afV310MightNote(f,o.dur);",b"if(sp.id==='not_al_dark')afV310MightNote(f,o.dur);"),
  'wrong':(b"if(sp.id==='al_dark')afV310MightNote(f,o.dur);",b"if(sp.id==='al_dark')for(const x of foes){x.growUntil=f.growUntil;afV310MightNote(x,o.dur);}"),
  'expired':(b"end:Math.min(elapsed+dur,u.growUntil)",b"end:elapsed+.05")
}
for name,(a,z) in m.items():
 assert b.count(a)==1;Path('red-'+name+'.html').write_bytes(b.replace(a,z))
PY
for opt in missing wrong expired;do
 if ONLY=ally-1-4-740-preview NEW=1 node test.cjs "red-$opt.html" "red-$opt" >"red-$opt.log" 2>&1;then echo "Unexpected acceptance $opt"; exit 1;fi
 grep -q 'AssertionError' "red-$opt.log"
 printf '%s rejected\n' "$opt"
done
