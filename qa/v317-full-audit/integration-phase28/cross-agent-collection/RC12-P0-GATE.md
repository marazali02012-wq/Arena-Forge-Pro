# RC1.2 independent P0 gate fix — 2026-12-12

Target: release/phase28-rc1 @ 2a8a3767a2113ee4b35483c781817e3f665e5a01; original p0-tests.sh blob 5d869bb9fc489b71e7e19caf04d149f8ab249fa5; patched blob 073d31b06184ecae838b11f633881210e324eb53. The release script does not exist on this QA branch, so deliver a reversible patch, not an add/add conflict.

Root cause: set -e alone does not propagate a failed command through successful grep/tail. Minimal fix enables pipefail, replaces ls|head stage selection with a quoted glob and checks that the file exists. No game, server, reward, HTML, atlas or balance change.

Run on a clean RC worktree: first verify git hash-object yayin/rc1/p0-tests.sh equals the original blob above; then run python3 <path>/rc12-p0-gate-regression.py yayin/rc1/p0-tests.sh <path>/rc12-p0-pipefail.patch; git apply --check <path>/rc12-p0-pipefail.patch; git apply <path>/rc12-p0-pipefail.patch. Rollback: git apply -R <path>/rc12-p0-pipefail.patch. Re-run full local P0 suite after applying; do not deploy.

Independent results: 7/7 shell fixture scenarios matched; original incorrectly returns 0 for both DB and native match subprocess failures; fixed returns 1, happy path returns 0, missing C5 returns 1. bash -n and exact Git blob reverse check passed. These are stubbed shell-control tests, not real DB/native matches.

Drive reconstruction: 15 HTML parts and 11 AAB parts SHA-256 match the transfer manifest. HTML 92541377 B 40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e; unsigned AAB 67969916 B 668272c5347a957837516224972719818db3fa0660066cf5473741e0b8dafe6f; ZIP CRC and embedded HTML match. Referee reconstructed by changing exactly two version markers: cd15ed9371d2beffd7a7f0077c87b099e0590051a244d6e96ac1ba21592d59ea. No private asset committed.

Real battle 740x360 and 800x360 independently blocked by Chromium ERR_BLOCKED_BY_ADMINISTRATOR on local HTTP and file URL. No independent visual or online acceptance; PostgreSQL/Node pg/ws and bundletool unavailable in this container. Prior reports not counted as new tests. Production, Play, release branch untouched. M37 newer Dot evidence is a 740px Sefer documentation commit 005b5cc; Sol combat/A02/A03 refs are ancestors of release. No rejected M12/P1/C2/C4 change reintroduced.
