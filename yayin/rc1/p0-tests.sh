#!/bin/bash
# RC1 P0 release tests (local only; never touches live Render/Supabase/Play).
# usage: yayin/rc1/p0-tests.sh RC_OUT_DIR ONLINE_SERVER_SRC_WITH_NODE_MODULES
# NODE_PATH must provide ws and pg (and playwright); CHROMIUM must point to a Chromium binary.
set -eo pipefail
OUT=$(readlink -f "$1"); RSRC=$(readlink -f "$2"); R=$(cd "$(dirname "$0")/../.." && pwd); S=$R/sunucu
REF=$OUT/referee.html; PKG=$OUT/index.html
C5_candidates=("$OUT"/*-c5v2.html); C5=${C5_candidates[0]}; test -f "$C5"
echo "== server DB chain (fresh disposable PostgreSQL)"; $R/yayin/rc1/fresh-pg.sh node --test $R/yayin/rc1/server-db-chain.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
cd $S
echo "== Google PKCE + cloud patch on A15+C5V2 input"; AFP_HTML=$C5 node --test google.test.cjs patch-cloud.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== four-seat client handshake/rejoin"; AFP_HTML=$PKG node --test kolosus/client.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== interrupted 2v2 command return"; AFP_PACKAGE_HTML=$PKG node --test qa/exit.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== unit: queue/session/receipt/delivery/gateway/profiles/payout/ranked"; node --test kolosus/queue.test.cjs kolosus/session.test.cjs kolosus/receipt.test.cjs kolosus/delivery.test.cjs kolosus/gateway.test.cjs kolosus/profiles.test.cjs champion/champion-payout-worker.test.cjs qa/ranked.test.cjs 2>&1 | grep -E "^# (tests|pass|fail)"
echo "== Kolosus 2v2 native match (4 Chromium clients + referee, RC package HTML)"; AFP_HTML=$PKG node $R/yayin/rc1/native_rc.cjs $S/kolosus/native.test.cjs 2>&1 | tail -12
echo "== real server entry point, 4 seats, referee tick, rejoin, bot transition (isolated copy, referee pin = RC)"
T=$(mktemp -d); cp -r $S $T/sunucu; H=$(sha256sum $REF | cut -c1-64); P=$(grep -o "const PIN='[0-9a-f]*'" $T/sunucu/kolosus/host.cjs | cut -d"'" -f2)
sed -i "s/$P/$H/" $T/sunucu/kolosus/host.cjs
# Astra mode-ledger test pins the package it compares; the isolated copy pins the package under test (reward function slice is what is compared).
HP=$(sha256sum $PKG | cut -c1-64); PP=$(grep -o -E "digest\('hex'\),'[0-9a-f]{64}'" $T/sunucu/qa/mode-ledger.test.cjs | grep -o -E "[0-9a-f]{64}"); sed -i "s/$PP/$HP/" $T/sunucu/qa/mode-ledger.test.cjs; cd $T/sunucu
RENDER_SRC=$RSRC AFP_PACKAGE_HTML=$PKG AFP_FOUR_HTML=$REF node --test qa/render.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Astra RC1 server: durable referee journal, restart and same-seat return over WebSocket (referee pin = RC)"
AFP_FOUR_HTML=$REF node --test kolosus/restart.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Astra RC1 SQL: managed progression / nine-mode authorization (fresh disposable PostgreSQL)"
$R/yayin/rc1/fresh-pg.sh node --test $T/sunucu/qa/authority.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Astra RC1 SQL: migration preflight/rollback/commit (fresh disposable PostgreSQL named rc1_rehearsal, as the test requires)"
AFP_PG_DBNAME=rc1_rehearsal $R/yayin/rc1/fresh-pg.sh node --test $T/sunucu/rc1/migration.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Astra RC1 SQL: nine-mode ledger vs RC package reward function, 63 results (base schema = migration files before mode-ledger.sql)"
AFP_PACKAGE_HTML=$PKG $R/yayin/rc1/fresh-pg.sh bash -c "node $R/yayin/rc1/astra-sql-base.cjs $T/sunucu && node --test $T/sunucu/qa/mode-ledger.test.cjs" 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Astra RC1 duel/client: stage client, receipt adapter, managed client, two-seat referee (RC package/referee)"
AFP_PACKAGE_HTML=$PKG node --test qa/stage-client.test.cjs qa/receipt-client.test.cjs 2>&1 | grep -E "^# (tests|pass|fail)"
AFP_PACKAGE_HTML=$PKG node --test qa/managed.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
AFP_FOUR_HTML=$REF node --test duel/referee.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Astra RC1 duel: two authenticated sockets -> native referee -> PostgreSQL (base schema fixture)"
AFP_DUEL_HTML=$REF AFP_PACKAGE_HTML=$PKG RENDER_SRC=$RSRC $R/yayin/rc1/fresh-pg.sh bash -c "node $R/yayin/rc1/astra-sql-base.cjs $T/sunucu >/dev/null && node --test $T/sunucu/duel/integration.test.cjs" 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
for t in champion/ack.test.cjs duel/finish.test.cjs qa/enroll.test.cjs; do
  echo "== Astra RC1 SQL: $t (base schema fixture)"; $R/yayin/rc1/fresh-pg.sh bash -c "node $R/yayin/rc1/astra-sql-base.cjs $T/sunucu >/dev/null && node --test $T/sunucu/$t" 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
done
echo "== Astra RC1 SQL: signed enrollment + trusted profile publisher (rc1_rehearsal, base schema + production tournament roles + enroll.sql)"
# import test reads ../../qa fixtures relative to the repository, so it runs from the repository copy (it has no build pin).
AFP_PG_DBNAME=rc1_rehearsal $R/yayin/rc1/fresh-pg.sh bash -c "node $R/yayin/rc1/astra-sql-base.cjs $S --import >/dev/null && node --test $S/qa/import.test.cjs" 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Astra Google QA identity (isolated PKCE, session-scoped logout)"
(cd $T/sunucu && AFP_PACKAGE_HTML=$PKG node --test qa/google-qa.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)")
cd /; rm -rf $T
