#!/usr/bin/env bash
# RC1.5 (3.60.327) private client + referee from the private FL3 index.html (a210e0a4…). Destination must be new.
# Every stage checks its exact input hash; the final outputs are pinned in rc15_stamp.py.
# usage: yayin/rc1/rebuild-rc15.sh PRIVATE_FL3_HTML NEW_PRIVATE_DIR
set -euo pipefail
umask 077
src=$(realpath "$1"); out=$(realpath -m "$2")
R=$(cd "$(dirname "$0")/../.." && pwd); cd "$R"
[[ ! -e "$out" ]] || { echo "destination exists: $out" >&2; exit 1; }
work=$(mktemp -d); trap 'rm -rf -- "$work"' EXIT
bash yayin/rc1/rebuild-qa326.sh "$src" "$work/qa326" >/dev/null           # bcd7f00e… (Astra QA326: WK2, echo, cloud, abandoned match)
cur=$work/qa326/index.html; n=0
for recipe in qa/c55/patch.py qa/fx/patch.py qa/swing/patch.py qa/swing/m10_rigid_blade.py \
    qa/m59-sweep/rigid_weapons.py qa/m59-sweep/m07_sharpen.py qa/m59-sweep/m29_walk_tone.py \
    qa/m59-sweep/m58_walk_tone.py qa/m59-sweep/m11_smooth.py; do
  n=$((n+1)); next=$work/$n.html
  (cd "$(dirname "$recipe")" && python3 "$(basename "$recipe")" "$cur" "$next" >/dev/null)
  echo "$(sha256sum "$next" | cut -c1-16)…  $recipe"
  cur=$next
done
python3 -I yayin/rc1/rc15_stamp.py "$cur" "$out"
sha256sum "$out/index.html" "$out/referee.html"
