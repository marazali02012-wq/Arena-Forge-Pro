#!/usr/bin/env bash
set -euo pipefail
backend=${1:?GPU backend}
apk=${2:?isolated QA APK}
case "$backend" in swiftshader_indirect|swangle) ;; *) exit 2;; esac
out="$PWD/native-battle-results/$backend"
mkdir -p "$out"
adb shell getprop ro.build.fingerprint > "$out/android-build.txt"
adb shell dumpsys SurfaceFlinger | awk '/GLES:|RenderEngine|Vulkan/{print}' > "$out/renderer.txt"
adb shell getprop | awk '/\[ro.hardware.egl\]|\[ro.hardware.vulkan\]|\[ro.kernel.qemu.gles\]/{print}' >> "$out/renderer.txt"
sha256sum "$apk" > "$out/apk-sha.txt"
printf '%s\n' "$backend" > "$out/requested-backend.txt"
AF_NATIVE_PROFILE=low AF_NATIVE_OUT="$out" bash qa/v315-matched/run.sh "$apk"
python3 - "$out" <<'PY'
import json, sys
from pathlib import Path
d=Path(sys.argv[1])/'low'
r=json.loads((d/'battle.json').read_text())
m=r['started']['map']
assert m == 'aftower0'
assert r['started']['seed']==51150 and r['summary']['canvas']==[1110,540]
assert r['summary']['screen']==[740,360] and r['summary']['renderer']=='2d'
live=[x for x in r['samples'] if x['playing'] and x['ready']]
assert len(live)>=3 and all(x['paintedMap']==x['map']==m for x in live)
assert (d/'android.pftrace').stat().st_size>0
print('V315_BACKEND_SUMMARY',json.dumps(dict(backend=d.parent.name,map=m,draw=r['summary']['draw'],raf=r['summary']['raf'],contacts=r['summary']['contacts'],elapsed=r['summary']['elapsed'])))
PY
