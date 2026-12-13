# RC1.5 Arena: Chromium vs Duet VM

2026-12-13, read-only isolated local match QA; no source/production/package changes. Duet d29cb9f5, full referee input SHA-256 `35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b`, Chromium Arena-compiled `bc59d58fe595d0e19437130659e6eb0839b4013a2ce629b93cf624693b7c7866`, Duet arena pack `5928635d353f9b6f4dbf880d36c6ae6ff6e029cc9206648198f67d4c3a74295e`. Chrome Headless Shell 142, real runtime; Node VM uses Duet production adapter. Same pre-boot RNG seed 4321 and FTUE marker, same chronological valid card command tape, no live services or databases.

- All 25 legal recorded commands accepted in each run; each finished at tick 568 / 56.8s, seat 1. Across 569 samples the exposed referee `s` statistics and both seats' `own` fields matched.
- First strict snapshot difference tick 84 / 8.4s at `minionDamage[0].offset` (floating-point visual offset). At that point the seeded RNG call counts were 16 vs 10, RNG states 2199945585 vs 3507863747. With Chrome also using the VM simulation clock (8400 ms at that tick) the difference remained. Clock alone is not an explanation; no cause beyond the comparison is confirmed.
- Equal winner and exposed stats do not establish full parity: full snapshots differ, portal and unit state groups were not separately projected. One normal mode/seed, not 2v2 or server/DB proof. No separate script/trace artifact attached; values independently observed in the test output.

Next differential: freeze a fixed legitimate tape and align per-tick projections for portal HP, unit positions/HP, targets, cards and actual hits. Keep Chrome and VM alternatives separate until accepted; do not switch production.
