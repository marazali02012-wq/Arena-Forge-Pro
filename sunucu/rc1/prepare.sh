#!/usr/bin/env bash
# Offline preparation. No credentials, network or production changes.
set -euo pipefail
umask 077
cd "$(dirname "$0")/../.."
src=${1:?absolute path to online service}
html=${2:?private RC1 referee HTML}
dest=${3:?new absolute output directory}
[[ "$dest" = /* && ! -e "$dest" ]]
[[ "$(git -C "$src" rev-parse HEAD)" = 6be25e5bbb3471ef68896626e134787d7fda77de ]]
[[ -z "$(git -C "$src" status --porcelain)" ]]
[[ "$(sha256sum "$html"|cut -d' ' -f1)" = 5c8771d1205b2e91f98ede40969479f97c62290a862e9efba7fa9e0d850af460 ]]
mkdir "$dest"
git -C "$src" archive HEAD -o "$dest/previous.tar"
mkdir "$dest/source"
tar xf "$dest/previous.tar" -C "$dest/source"
node sunucu/stage-server.cjs "$dest/source" "$dest/server"
node --check "$dest/server/server.js"
install -m 600 "$html" "$dest/referee.html"
node sunucu/rc1/migration.cjs check >"$dest/check.sql"
node sunucu/rc1/migration.cjs apply >"$dest/apply.sql"
git rev-parse HEAD >"$dest/game-commit"
(cd "$dest" && find server -type f -print0 |sort -z | xargs -0 sha256sum >SHA256SUMS &&
 sha256sum check.sql apply.sql previous.tar referee.html game-commit >>SHA256SUMS &&
 sha256sum -c --quiet SHA256SUMS)
