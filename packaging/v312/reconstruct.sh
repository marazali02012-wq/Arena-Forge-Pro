#!/usr/bin/env bash
set -euo pipefail
d="$(mktemp -d)"
trap 'rm -rf "$d"' EXIT
echo 'a7b255b92b5cbe92b54bb7213f8061074b0a5d784581ba4a834dc1ad1e26efbf  v310-source/index.html' | sha256sum -c
echo '3a9b338fc0c9b072f88c178220ad826d963d91f48397b6fa21ea0763a5c3f29e  packaging/v310-android/patch.zst' | sha256sum -c
zstd -d --patch-from=v310-source/index.html packaging/v310-android/patch.zst -o "$d/index.html"
prep="$PWD/packaging/v311-android/apply.py"
(cd "$d"; python3 "$prep")
install -Dm644 "$d/fixed.html" app/src/main/assets/www/index.html
python3 tools/set-version.py 311
echo '0b60e2b63dbcc4a20df49a461c2c8c3936ce7c026856249c8e6d0aae94b68adf  app/src/main/assets/www/index.html' | sha256sum -c
in=app/src/main/assets/www/index.html
for stage in heroic fairbot nine-video combat-readability pve-melee-spacing approach-footwork roster-footwork spear-arm-fallback shared-2d-combat-arms; do
  python3 "qa/v311/$stage/apply.py" "$in" "$d/$stage.html"
  in="$d/$stage.html"
done
echo "b2e1d6bebb957fe5f8e12a13e0d17bbac70e5294d08fbf913bed03ef11b8b28a  $in" | sha256sum -c
install -Dm644 "$in" app/src/main/assets/www/index.html
python3 tools/set-version.py 312
python3 tools/set-version.py 312 --check
echo 'b6c10399108c9b2a208b161b8c689df6f2e5d0ee5a2bd573108a6e3992c28b2e  app/src/main/assets/www/index.html' | sha256sum -c
