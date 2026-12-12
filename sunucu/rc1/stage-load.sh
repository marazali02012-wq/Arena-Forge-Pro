#!/usr/bin/env bash
set -euo pipefail
# Run from the isolated online-server checkout. Never serve the test doubles externally.
dir="$(cd "$(dirname "$0")" && pwd)"
node "$dir/../stage-server.cjs" "$PWD" "$PWD/qa-stage"
node - <<'JS'
const fs=require('node:fs'),f='qa-stage/server.js',s=fs.readFileSync(f,'utf8');
const bound=s.replace("server.listen(PORT, '0.0.0.0'", "server.listen(PORT, '127.0.0.1'");
if(bound===s||bound.includes("'0.0.0.0'"))throw Error('unsafe bind');
fs.writeFileSync(f,bound);
JS
cp "$dir/render-load.cjs" qa-load.cjs
