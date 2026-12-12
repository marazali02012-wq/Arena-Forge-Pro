#!/usr/bin/env bash
set -euo pipefail
# Usage: CHROME=/path/chromium ./run-pair.sh /absolute/base.html 800 /absolute/evidence
root=$(dirname "$(realpath "$0")")
src=$(realpath "$1")
width=${2:?Specify width: 740 or 800}
dest=${3:?Supply a fresh absolute proof directory}
: "${CHROME:?Set CHROME to a local Chromium executable}"
mkdir -p "$dest"
python "$root/apply.py" "$src" "$dest/candidate.html"
AFQV_EXPECT=red timeout 220s python "$root/verify-native.py" "$src" d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b "$width" "$dest/red-$width"
AFQV_EXPECT=green timeout 220s python "$root/verify-native.py" "$dest/candidate.html" c46a15b7dc1571164b363bd5fbb7a45de2f96ced59ca45d32f0965dac6d1d92b "$width" "$dest/green-$width"
