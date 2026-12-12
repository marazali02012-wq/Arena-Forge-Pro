#!/usr/bin/env bash
# Private isolated QA kit. Prepare from a clean checkout and pinned private assets.
set -euo pipefail
umask 077
cd "$(dirname "$0")/../.."
src=${1:?online service checkout}
ref=${2:?referee HTML}
client=${3:?RC1 package HTML}
dest=${4:?new private directory}
[[ "$(sha256sum "$client"|cut -d' ' -f1)" = f1fa8c4006581d935d6a198e6a17c32cb737d44a9908788c74eae742a7f5c0f5 ]]
bash sunucu/rc1/prepare.sh "$src" "$ref" "$dest"
install -m 600 "$client" "$dest/client.bin"
cp sunucu/rc1/{client.cjs,stage-client.cjs,import.cjs,QA.md} "$dest"
git archive HEAD sunucu qa/v317-full-audit/integration-phase28/kolosus-tournament >"$dest/sources.tar"
cp qa/v317-full-audit/integration-phase28/kolosus-tournament/profile-publisher.sql "$dest"
cd "$dest"
sha256sum client.bin client.cjs stage-client.cjs import.cjs QA.md sources.tar profile-publisher.sql >>SHA256SUMS
sha256sum -c --quiet SHA256SUMS
zip -q -1 -r "$dest.zip" server referee.html client.bin client.cjs stage-client.cjs import.cjs sources.tar previous.tar QA.md profile-publisher.sql check.sql apply.sql game-commit SHA256SUMS
unzip -tq "$dest.zip"
