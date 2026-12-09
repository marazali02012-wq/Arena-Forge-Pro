#!/usr/bin/env bash
set -euo pipefail
[[ $# == 2 ]] || { echo "usage: bash verify.sh <exact-v317.html> <existing-output-parent>"; exit 64; }
here="$(cd "$(dirname "$0")" && pwd)"
src="$(realpath "$1")"; target="$(realpath "$2")"
[[ -d "$target" ]]
: "${CHROME:?local Chromium file}" "${QA_WS_MODULE:?local ws module path}"
printf '%s  %s\n' 591a4bb8d0caa207abd48b1bb4871dca928bd3b1e6a84d6ac919286e48b94b7b "$src" | sha256sum -c -
python "$here/assemble.py" "$target/candidate"
cd "$target/candidate"
node --check kolosus-integrated/client.cjs
node --check kolosus-integrated/relay.cjs
node kolosus-team-verdict/check.cjs
python kolosus-integrated/check-rejoin-next.py
for width in 740 800; do
  QA_HEAL=1 QA_TERMINAL_RETRY=1 python kolosus-integrated/browser.py "$src" "$target/$width" "$width"
done
