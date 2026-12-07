#!/usr/bin/env bash
set -euo pipefail
work="${1:?absolute QA folder}"
bash qa/arena-canvas-tint/reconstruct.sh "$work"
python3 qa/arena-outline-cache/apply.py "$work/tint.html" "$work/outline.html"
echo "080766af18f6946d2aa83358166610a353776f6d0f97cfd69b9f4d3eb6b2c27d  $work/outline.html" | sha256sum -c
