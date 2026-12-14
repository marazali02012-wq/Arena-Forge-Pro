#!/bin/sh
# Local QA only. Requires prior effect-owners-0725 replay scripts and an authorized private R4 source.
set -eu
[ "$#" = 3 ] || { echo "usage: replay.sh R4.html PRIOR_QA_DIRECTORY NONEXISTENT_PRIVATE_OUTPUT_DIRECTORY" >&2; exit 2; }
R=$1 P=$2 D=$3
umask 077
mkdir "$D"
PIN=c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743
OUT=50c4be4f6bc3ac2008ed451b907cc8b094a3be34d4e0a7228d3248b0f012fe0c
node "$P/m47-cue.cjs" "$R" "$D/m47.html" > "$D/m47.json"
python3 "$P/sheet-guard.py" "$R" "$D/m47.html" > "$D/owners.html"
python3 - "$D" "$P" "$PIN" "$OUT" <<'PY'
from pathlib import Path
import sys
d,p=map(Path,sys.argv[1:3])
pin,out=sys.argv[3:]
s=(p/'m47-cue.cjs').read_text()
key='a.notEqual(def,ownWind);a.notEqual(cue,ownCue);'
assert s.count(key)==1
s=s.replace(key,key+"""
const bundle=fs.readFileSync(process.argv[3],'utf8');
a.equal(sha(bundle),process.argv[4]);
for(const marker of [ownWind,ownCue]) a.equal(bundle.split(marker).length,2);""")
s=s.split('if(process.argv[3]){')[0]
(d/'m47-combined.cjs').write_text(s)
s=(p/'extract.py').read_text()
key="=='"+pin+"'"
assert s.count(key)==1
(d/'extract.py').write_text(s.replace(key,'==sys.argv[2]'))
PY
python3 "$D/extract.py" "$R" "$PIN" > "$D/stock.js"
python3 "$D/extract.py" "$D/owners.html" "$OUT" > "$D/owners.js"
node "$D/m47-combined.cjs" "$R" "$D/owners.html" "$OUT" > "$D/m47-bundle.json"
node "$P/trace.cjs" "$D/stock.js" "$D/owners.js" > "$D/m57-local.json"
node "$P/net-guard.cjs" "$P/trace.cjs" "$D/stock.js" "$D/owners.js" > "$D/m57-net.json"
python3 - "$D" "$OUT" <<'PY'
import json,sys
from pathlib import Path
p=Path(sys.argv[1])
counts=[json.loads((p/'m47-bundle.json').read_text())['cases'],*(len(json.loads((p/x).read_text())) for x in ('m57-local.json','m57-net.json'))]
assert counts==[144,156,84], counts
print('candidate SHA-256',sys.argv[2],'; source replay counts',counts)
PY
