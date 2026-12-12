#!/bin/bash
# RC1 P0 release tests (local only; never touches live Render/Supabase/Play).
# usage: yayin/rc1/p0-tests.sh RC_OUT_DIR ONLINE_SERVER_SRC_WITH_NODE_MODULES
# NODE_PATH must provide ws and pg (and playwright); CHROMIUM must point to a Chromium binary.
set -e
OUT=$(readlink -f "$1"); RSRC=$(readlink -f "$2"); R=$(cd "$(dirname "$0")/../.." && pwd); S=$R/sunucu
REF=$OUT/referee.html; PKG=$OUT/index.html; C5=$(ls $OUT/*-c5v2.html | head -1)
echo "== server DB chain (fresh disposable PostgreSQL)"; $R/yayin/rc1/fresh-pg.sh node --test $R/yayin/rc1/server-db-chain.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
cd $S
echo "== Google PKCE + cloud patch on A15+C5V2 input"; AFP_HTML=$C5 node --test google.test.cjs patch-cloud.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== four-seat client handshake/rejoin"; AFP_HTML=$PKG node --test kolosus/client.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== interrupted 2v2 command return"; AFP_PACKAGE_HTML=$PKG node --test qa/exit.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== unit: queue/session/receipt/delivery/gateway/profiles/payout/ranked"; node --test kolosus/queue.test.cjs kolosus/session.test.cjs kolosus/receipt.test.cjs kolosus/delivery.test.cjs kolosus/gateway.test.cjs kolosus/profiles.test.cjs champion/champion-payout-worker.test.cjs qa/ranked.test.cjs 2>&1 | grep -E "^# (tests|pass|fail)"
echo "== Kolosus 2v2 native match (4 Chromium clients + referee, RC package HTML)"; AFP_HTML=$PKG node $R/yayin/rc1/native_rc.cjs $S/kolosus/native.test.cjs 2>&1 | tail -12
echo "== real server entry point, 4 seats, referee tick, rejoin, bot transition (isolated copy, referee pin = RC)"
T=$(mktemp -d); cp -r $S $T/sunucu; H=$(sha256sum $REF | cut -c1-64); P=$(grep -o "const PIN='[0-9a-f]*'" $T/sunucu/kolosus/host.cjs | cut -d"'" -f2)
sed -i "s/$P/$H/" $T/sunucu/kolosus/host.cjs; cd $T/sunucu
RENDER_SRC=$RSRC AFP_PACKAGE_HTML=$PKG AFP_FOUR_HTML=$REF node --test qa/render.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"; rm -rf $T
