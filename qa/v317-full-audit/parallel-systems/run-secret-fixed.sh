#!/usr/bin/env bash
set -euo pipefail
d="$(cd "$(dirname "$0")" && pwd)"
h="$(realpath "$1")"
sha=205362b2842ffef77a902a3356b0f8d413528ff30bb37c373d4b4268ed7e1ddc
test "$(sha256sum "$h" | cut -d' ' -f1)" = "$sha"
o="$(mktemp -d)"
export CHROMIUM="${CHROMIUM:-/workspace/shared/km-p0-natural/tools/chrome-headless-shell-linux64/chrome-headless-shell}"
cd "${AFP_SYSTEMS_SERVER:-/workspace/shared/afp-b04/.local-h02-server}"
test "$(sha256sum candidate.js | cut -d' ' -f1)" = 6bcada581d0643832da9baee62bd5eabd19d635daf9576f8753b4cb1b47ba23a
PORT=27943 E2E_CHILD=1 E2E_AUTH=1 SUPABASE_URL=http://127.0.0.1:9 SUPABASE_PUBLISHABLE_KEY=local-only SUPABASE_SECRET_KEY=local-only AFP_TROPHY_AUTHORITY_ENABLED=1 node test/browser-bootstrap.js >"$o/server.log" 2>&1 &
spid=$!
trap 'kill "$spid" 2>/dev/null || true' EXIT
for i in $(seq 1 35); do curl --noproxy '*' --max-time 1 -sf http://127.0.0.1:27943/health >/dev/null && break; sleep .2; done
cd "$o"
printf 'Proof directory: %s\n' "$o"
QA_MODE=secret QA_PORT=27943 QA_SHA="$sha" python -u "$d/verify-secret-fixed.py" "$h" | tee run.log
