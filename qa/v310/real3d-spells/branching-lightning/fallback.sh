#!/usr/bin/env bash
set -euo pipefail
OPT=(ONLY=ally-1-4-740-preview QUICK=1 DENSE=1)
env "${OPT[@]}" node test.cjs old.html fall-stock
for m in NOGL LOSS FAIL;do
 env "${OPT[@]}" NEW=1 "$m=1" node test.cjs new.html "fall-$m"
 python compare.py fall-stock/result.json "fall-$m/result.json"
done
env "${OPT[@]}" FORCE_ZIG=1 node test.cjs old.html fall-zig-stock
env "${OPT[@]}" FORCE_ZIG=1 NEW=1 FAIL=1 node test.cjs new.html fall-zig-fail
python compare.py fall-zig-stock/result.json fall-zig-fail/result.json
node - <<'JS'
const t=require('./fall-zig-fail/result.json').rows[0].trace[10];
if(!(t.zigs.length&&t.zigs.length===t.live.length&&!t.atlasResolved&&t.failCount===1))throw Error('native zig fallback not restored');
console.log('direct 2D zig fallback',t.zigs.length);
JS
