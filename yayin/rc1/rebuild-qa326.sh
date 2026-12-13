#!/usr/bin/env bash
# Input is the extracted private FL3 index.html. Destination must be new.
set -euo pipefail
umask 077
src=$(realpath "$1")
out=$(realpath -m "$2")
cd "$(dirname "$0")/../.."
mkdir "$out"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
for recipe in qa/astra-render/combined-render-wk2-326.py qa/echo/echo_receipt326.py \
    qa/echo/echo_replay_guard326.py qa/cloud/cloud_fence326.py qa/cloud/manual326.py \
    qa/account/abandoned_match326.py; do
    next="$work/$(basename "$recipe").html"
    python3 -I "$recipe" "$src" "$next"
    src=$next
done
python3 -I yayin/rc1/referee326.py "$src" "$out/referee.html"
mv "$src" "$out/index.html"
sha256sum "$out/index.html" "$out/referee.html"
