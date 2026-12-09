#!/usr/bin/env bash
set -eu
base="$(cd "$(dirname "$0")"&&pwd)"
mode="$1"; port="$2"; h="$(realpath "$3")"
dir="$base/../.local-h02-server"; job="$base/${4:-$mode}"
cd "$dir"
env PORT="$port" E2E_CHILD=1 E2E_AUTH=1 SUPABASE_URL=http://127.0.0.1:9 SUPABASE_PUBLISHABLE_KEY=local-only SUPABASE_SECRET_KEY=local-only AFP_TROPHY_AUTHORITY_ENABLED=1 node test/browser-bootstrap.js > "$job/server.log" 2>&1 &
spid=$!
trap 'kill "$spid" 2>/dev/null || true' EXIT
for i in $(seq 1 35); do if curl --noproxy '*' --max-time 1 -s "http://127.0.0.1:$port/health" >/dev/null; then break; fi; sleep .2; done
cd "$job"
QA_MODE="$mode" QA_PORT="$port" CHROMIUM=/workspace/shared/km-p0-natural/tools/chrome-headless-shell-linux64/chrome-headless-shell python "$base/verify-guide.py" "$h" > run.log 2>&1
