#!/usr/bin/env bash
set -euo pipefail
d="$(mktemp -d)"
trap 'rm -rf "$d"' EXIT
bash packaging/v312/reconstruct.sh
cp app/src/main/assets/www/index.html "$d/v312-exact.html"
zstd -d --patch-from=v310-source/index.html packaging/v310-android/patch.zst -o "$d/index.html"
prep="$PWD/packaging/v311-android/apply.py"
(cd "$d"; python3 "$prep")
install -Dm644 "$d/fixed.html" app/src/main/assets/www/index.html
python3 tools/set-version.py 311
python3 qa/flow-recovery/flow-reset.py app/src/main/assets/www/index.html "$d/flow-tempo.html" qa/v311/fairbot/apply.py qa/v311/nine-video/apply.py
python3 qa/flow-recovery/contact-keep.py "$d/flow-tempo.html" "$d/v312-exact.html" "$d/flow-final.html"
echo "8f3d0ee7cff4d567b66a370d7cb9f65678c8f68b0aa0946d66ad6f3b5d465597  $d/flow-final.html" |sha256sum -c
install -Dm644 "$d/flow-final.html" app/src/main/assets/www/index.html
python3 tools/set-version.py 313
python3 tools/set-version.py 313 --check
echo 'c4d99ca39e2abb3979a8a85d1dc4c2ce186a33e82a5bfc6511df847e83e504d5  app/src/main/assets/www/index.html' |sha256sum -c
