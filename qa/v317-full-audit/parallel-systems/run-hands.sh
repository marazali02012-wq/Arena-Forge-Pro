#!/usr/bin/env bash
set -euo pipefail
d="$(cd "$(dirname "$0")" && pwd)"
export CHROMIUM="${CHROMIUM:-/workspace/shared/km-p0-natural/tools/chrome-headless-shell-linux64/chrome-headless-shell}"
cd "${AFP_SYSTEMS_SERVER:-/workspace/shared/afp-b04/.local-h02-server}"
test "$(sha256sum candidate.js | cut -d' ' -f1)" = 6bcada581d0643832da9baee62bd5eabd19d635daf9576f8753b4cb1b47ba23a
PORT=27941 E2E_CHILD=1 E2E_AUTH=1 SUPABASE_URL=http://127.0.0.1:9 SUPABASE_PUBLISHABLE_KEY=local-only SUPABASE_SECRET_KEY=local-only AFP_TROPHY_AUTHORITY_ENABLED=1 node test/browser-bootstrap.js >"$d/hands-server.log" 2>&1 &
spid=$!
trap 'kill "$spid" 2>/dev/null || true' EXIT
for i in $(seq 1 35); do curl --noproxy '*' --max-time 1 -sf http://127.0.0.1:27941/health >/dev/null && break; sleep .2; done
cd "$d"
QA_MODE=dark QA_PORT=27941 QA_VARIANT="$1" QA_EXPECT_SHA="$2" python -u compare-hands.py "$3" >"hands-${1}.log" 2>&1
