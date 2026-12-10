#!/usr/bin/env bash
set -euo pipefail
d="$(cd "$(dirname "$0")" && pwd)"
test "$(sha256sum "$d/v320.html" | cut -d' ' -f1)" = 585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777
cd /workspace/shared/afp-b04/.local-h02-server
PORT=27941 E2E_CHILD=1 E2E_AUTH=1 SUPABASE_URL=http://127.0.0.1:9 SUPABASE_PUBLISHABLE_KEY=local-only SUPABASE_SECRET_KEY=local-only AFP_TROPHY_AUTHORITY_ENABLED=1 node test/browser-bootstrap.js >"$d/server.log" 2>&1 &
spid=$!
trap 'kill "$spid" 2>/dev/null || true' EXIT
for i in $(seq 1 35); do curl --noproxy '*' --max-time 1 -sf http://127.0.0.1:27941/health >/dev/null && break; sleep .2; done
cd "$d"
QA_MODE=dark QA_PORT=27941 CHROMIUM=/workspace/shared/km-p0-natural/tools/chrome-headless-shell-linux64/chrome-headless-shell python -u verify.py v320.html > run.log 2>&1
