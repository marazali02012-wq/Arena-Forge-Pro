#!/bin/bash
# RC1 P0 release tests (local only; never touches live Render/Supabase/Play).
# usage: yayin/rc1/p0-tests.sh RC_OUT_DIR ONLINE_SERVER_SRC_WITH_NODE_MODULES
# NODE_PATH must provide ws and pg (and playwright); CHROMIUM must point to a Chromium binary.
set -eo pipefail
OUT=$(readlink -f "$1"); RSRC=$(readlink -f "$2"); R=$(cd "$(dirname "$0")/../.." && pwd); S=$R/sunucu
REF=$OUT/referee.html; PKG=$OUT/index.html
# Reject unexpected artifacts before running any tests. Never derive expected hashes from input.
[[ "$(sha256sum "$PKG" | cut -d' ' -f1)" = 94a8747f45e986498c8d38d91d1d527a26df0fb700a7c5883f64591a3afc21da ]]
[[ "$(sha256sum "$REF" | cut -d' ' -f1)" = 35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b ]]
C5_candidates=("$OUT"/*-c5v2.html); C5=${C5_candidates[0]}  # optional since RC1.5: only the patch-cloud patcher test needs the old A15+C5V2 input
echo "== server DB chain (fresh disposable PostgreSQL)"; $R/yayin/rc1/fresh-pg.sh node --test --test-reporter=tap $R/yayin/rc1/server-db-chain.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
cd $S
echo "== Google PKCE race guards on the packaged HTML (AFP_PACKAGED, b72e1075)"; AFP_PACKAGED=1 AFP_HTML=$PKG node --test --test-reporter=tap google.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
if [[ -f "$C5" ]]; then echo "== cloud patcher on A15+C5V2 input"; AFP_HTML=$C5 node --test --test-reporter=tap patch-cloud.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
else echo "== cloud patcher: SKIP (no A15+C5V2 input; patch-cloud.cjs unchanged since RC1.4b 066c50be, cloud behaviour is tested on the package below)"; fi
echo "== four-seat client handshake/rejoin"; AFP_HTML=$PKG node --test --test-reporter=tap kolosus/client.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== interrupted 2v2 command return"; AFP_PACKAGE_HTML=$PKG node --test --test-reporter=tap qa/exit.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== unit: queue/session/disconnect/receipt/delivery/gateway/profiles/payout/ranked"; node --test --test-reporter=tap kolosus/queue.test.cjs kolosus/session.test.cjs kolosus/disconnect.test.cjs kolosus/receipt.test.cjs kolosus/delivery.test.cjs kolosus/gateway.test.cjs kolosus/profiles.test.cjs champion/champion-payout-worker.test.cjs qa/ranked.test.cjs 2>&1 | grep -E "^# (tests|pass|fail)"
echo "== Kolosus 2v2 native match (4 Chromium clients + referee, RC package HTML)"; AFP_HTML=$PKG node $R/yayin/rc1/native_rc.cjs $S/kolosus/native.test.cjs 2>&1 | tail -12
echo "== real server entry point, 4 seats, referee tick, rejoin, bot transition (isolated copy, referee pin = RC)"
# Test exactly the pinned source. Do not rewrite the host or SQL test hashes.
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
cp -r "$S" "$T/sunucu"; cd "$T/sunucu"
RENDER_SRC=$RSRC AFP_PACKAGE_HTML=$PKG AFP_FOUR_HTML=$REF node --test --test-reporter=tap qa/render.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Astra RC1 server: durable referee journal, restart and same-seat return over WebSocket (referee pin = RC)"
AFP_FOUR_HTML=$REF node --test --test-reporter=tap kolosus/restart.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Astra RC1 SQL: managed progression / nine-mode authorization (fresh disposable PostgreSQL)"
$R/yayin/rc1/fresh-pg.sh node --test --test-reporter=tap $T/sunucu/qa/authority.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Astra RC1 SQL: migration preflight/rollback/commit (fresh disposable PostgreSQL named rc1_rehearsal, as the test requires)"
AFP_PG_DBNAME=rc1_rehearsal $R/yayin/rc1/fresh-pg.sh node --test --test-reporter=tap $T/sunucu/rc1/migration.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Claude RC1.5 SQL: final migration with 1v1/2v2 PostgreSQL journals, ChatGPT readiness gate, running-match refusal, guarded rollback, re-apply"
AFP_PG_DBNAME=rc1_rehearsal $R/yayin/rc1/fresh-pg.sh node --test --test-reporter=tap $T/sunucu/rc1/journal-migration.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Claude RC1.5 SQL: one payout per player per match (12 parallel 1v1/2v2 finishes, journal replay race, one grant per room)"
AFP_PG_DBNAME=rc1_rehearsal $R/yayin/rc1/fresh-pg.sh node --test --test-reporter=tap $T/sunucu/qa/one-payout.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== ChatGPT RC1.5 native 1v1 ranked trophies through the journal (89c2a6e6 integrated, 7bf4ec90 acceptance)"
AFP_PG_DBNAME=rc1_rehearsal $R/yayin/rc1/fresh-pg.sh node --test --test-reporter=tap $T/sunucu/duel/rank-journal.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Dot/ChatGPT late receipt guard (f4cecb19) and ranked native duel requires the PostgreSQL journal (dfac90dd/60141079)"
node --test --test-reporter=tap $T/sunucu/rc1/late-result.test.cjs $T/sunucu/stage-journal-guard.test.cjs 2>&1 | grep -E "^# (pass|fail)"
echo "== ChatGPT RC1.5 atomic rollback (journals + guarded core in one transaction): generator 8 + real PostgreSQL acceptance"
node --test --test-reporter=tap $T/sunucu/rc1/atomic-rollback.test.cjs 2>&1 | grep -E "^# (pass|fail)"
AFP_PG_DBNAME=rc1_rehearsal $R/yayin/rc1/fresh-pg.sh node --test --test-reporter=tap $T/sunucu/rc1/atomic-pg.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Astra RC1 SQL: nine-mode ledger vs RC package reward function, 63 results (base schema = migration files before mode-ledger.sql)"
AFP_PACKAGE_HTML=$PKG $R/yayin/rc1/fresh-pg.sh bash -c "node $R/yayin/rc1/astra-sql-base.cjs $T/sunucu && node --test --test-reporter=tap $T/sunucu/qa/mode-ledger.test.cjs" 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Astra RC1 duel/client: stage client, receipt adapter, managed client, two-seat referee (RC package/referee)"
AFP_PACKAGE_HTML=$PKG node --test --test-reporter=tap qa/stage-client.test.cjs qa/receipt-client.test.cjs 2>&1 | grep -E "^# (tests|pass|fail)"
AFP_PACKAGE_HTML=$PKG node --test --test-reporter=tap qa/managed.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
AFP_FOUR_HTML=$REF node --test --test-reporter=tap duel/referee.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Astra RC1 duel: two authenticated sockets -> native referee -> PostgreSQL (base schema fixture)"
AFP_DUEL_HTML=$REF AFP_PACKAGE_HTML=$PKG RENDER_SRC=$RSRC $R/yayin/rc1/fresh-pg.sh bash -c "node $R/yayin/rc1/astra-sql-base.cjs $T/sunucu >/dev/null && node --test --test-reporter=tap $T/sunucu/duel/integration.test.cjs" 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
for t in champion/ack.test.cjs duel/finish.test.cjs qa/enroll.test.cjs; do
  echo "== Astra RC1 SQL: $t (base schema fixture)"; $R/yayin/rc1/fresh-pg.sh bash -c "node $R/yayin/rc1/astra-sql-base.cjs $T/sunucu >/dev/null && node --test --test-reporter=tap $T/sunucu/$t" 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
done
echo "== Astra RC1 SQL: signed enrollment + trusted profile publisher (rc1_rehearsal, base schema + production tournament roles + enroll.sql)"
# import test reads ../../qa fixtures relative to the repository, so it runs from the repository copy (it has no build pin).
AFP_PG_DBNAME=rc1_rehearsal $R/yayin/rc1/fresh-pg.sh bash -c "node $R/yayin/rc1/astra-sql-base.cjs $S --import >/dev/null && node --test --test-reporter=tap $S/qa/import.test.cjs" 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
for t in qa/rc12/facts.test.cjs qa/rc12/journal.test.cjs; do
  echo "== Astra RC1.2 SQL: $t (base schema fixture)"; $R/yayin/rc1/fresh-pg.sh bash -c "node $R/yayin/rc1/astra-sql-base.cjs $T/sunucu >/dev/null && node --test --test-reporter=tap $T/sunucu/$t" 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
done
echo "== Astra RC1.4 reset keeps cloud progress (qa/rc12/reset-cloud.test.cjs)"; AFP_HTML=$PKG $R/yayin/rc1/fresh-pg.sh bash -c "node $R/yayin/rc1/astra-sql-base.cjs $T/sunucu >/dev/null && AFP_DISPOSABLE_DB=yes node --test --test-reporter=tap $T/sunucu/qa/rc12/reset-cloud.test.cjs" 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== ChatGPT RC restore/write race (exact package HTML)"
AFP_HTML=$PKG node --test --test-reporter=tap "$R/qa/v317-full-audit/integration-phase28/cross-agent-collection/cloud-restore-write-lock.test.cjs" 2>&1 | grep -E "^(not )?ok|^# (pass|fail)"
echo "== Astra Google QA identity (isolated PKCE, session-scoped logout)"
(cd $T/sunucu && AFP_PACKAGE_HTML=$PKG node --test --test-reporter=tap qa/google-qa.test.cjs 2>&1 | grep -E "^(not )?ok|^# (pass|fail)")
cd /; rm -rf $T
