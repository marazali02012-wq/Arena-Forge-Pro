#!/usr/bin/env bash
set -euo pipefail
work="${1:?absolute QA working folder}"
mkdir -p "$work"
bash packaging/recovery-apk/reconstruct.sh
export OLD=app/src/main/assets/www/index.html
python3 qa/play-preflight/apply.py "$OLD" "$work/candidate.html"
echo "e8b71c26100a17cbce2b25da6a85c840dcd5ffc2e36f37846040f327269bd84c  $work/candidate.html" | sha256sum -c
python3 qa/m01-baked-fallback/patch-m01.py "$work/candidate.html" qa/m01-baked-fallback/m01-mesh.webp "$work/m01.html"
python3 qa/tank-baked-fallback/patch-tank.py "$work/m01.html" qa/tank-baked-fallback/tank-clear.webp "$work/tank.html"
python3 qa/melee-batch-fallback/patch-group.py "$work/tank.html" qa/melee-batch-fallback/assets "$work/group.html"
python3 qa/melee-budget-fallback/patch-budget.py "$work/group.html" qa/melee-budget-fallback/assets qa/melee-budget-fallback/bitmap-pool.js "$work/budget.html"
python3 qa/melee-final-fallback/patch-melee3.py "$work/budget.html" qa/melee-final-fallback/assets "$work/melee3.html"
python3 qa/bow-fallback/patch-bow.py "$work/melee3.html" qa/bow-fallback/assets "$work/bow.html"
python3 qa/cast-fallback/patch-cast.py "$work/bow.html" qa/cast-fallback/assets "$work/cast.html"
python3 qa/tech-fallback/patch-tech.py "$work/cast.html" qa/tech-fallback/assets "$work/tech.html"
echo "fe31047ab0a43fda3ce35fa0c3e3dd493fb8eb7b9fdd8e90da47acc061fd408e  $work/tech.html" |sha256sum -c
