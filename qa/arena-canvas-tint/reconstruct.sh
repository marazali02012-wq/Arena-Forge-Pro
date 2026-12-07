#!/usr/bin/env bash
set -euo pipefail
work="${1:?absolute QA working folder}"
bash qa/final-regression/reconstruct-qa.sh "$work"
python3 qa/arena-canvas-tint/apply.py "$work/tech.html" "$work/tint.html"
echo "d4f3db35f3f2214f6e640c58426fa7650805f0f2213cdb60f2f8405338cf0f02  $work/tint.html" | sha256sum -c
