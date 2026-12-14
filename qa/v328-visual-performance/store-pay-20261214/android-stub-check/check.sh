#!/usr/bin/env bash
# Google Maven/SDK indirilemediği için yalnız tip ve sözdizimi denetimi: Play Billing 9 ve Android API'lerinin köprünün kullandığı
# kısımları elle yazılmış taslaklarla (stubs.txt, imzalar developer.android.com PBL 9 başvurusuna göre) derlenir. Gerçek AAR/SDK derlemesi değildir.
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../../.." && pwd); T=$(mktemp -d)
python3 - "$H/stubs.txt" "$T/src" <<'PY'
import sys,os
cur=None
for line in open(sys.argv[1],encoding='utf-8'):
    if line.startswith('## '):cur=os.path.join(sys.argv[2],line[3:].strip());os.makedirs(os.path.dirname(cur),exist_ok=True);open(cur,'w').close()
    elif cur:open(cur,'a',encoding='utf-8').write(line)
PY
javac -Xlint:all -Werror -d "$T/out" $(find "$T/src" -name '*.java') "$R/app/src/main/java/com/arenaforgepro/game/PlayBillingBridge.java"
echo "PlayBillingBridge taslak API ile derlendi (uyarısız)"
