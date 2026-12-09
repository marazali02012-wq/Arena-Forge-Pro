#!/usr/bin/env bash
# Pass the exact candidate HTML, and paths containing the four known batch QA scripts and bow QA.
set -eu
h="$(realpath "$1")"; one="$(realpath "$2")"; two="$(realpath "$3")"; three="$(realpath "$4")"; four="$(realpath "$5")"; arrow="$(realpath "$6")"
r="$(cd "$(dirname "$0")" && pwd)"
test "$(sha256sum "$h"|cut -d' ' -f1)" = 062050b4000508e7c4c70ec2810befee77bd2f858d78136fafa43d203092700a
: "${CHROMIUM:?Set Chromium path}"
mkdir -p quick
cp "$four/fixture.js" quick/
sed 's/window.__qaCaptureFx=true/window.__qaCaptureFx=false/' "$four/verify.py" > quick/verify.py
(
 python "$one/verify.py" "$h" 1 > 1.log 2>&1
 python "$two/verify.py" "$h" 2 > 2.log 2>&1
 python "$arrow/verify.py" "$h" "$arrow/fixture.js" bow >bow.log 2>&1
)& a=$!
(
 python "$three/verify.py" "$h" 3 >3.log 2>&1
 python quick/verify.py "$h" 4 >4.log 2>&1
)& b=$!
wait "$a"; wait "$b"
python "$r/collect.py" "$one/pack.json" .
