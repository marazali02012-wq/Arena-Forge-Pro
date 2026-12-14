# V328 private Dot + ChatGPT cross-agent QA composition

No proprietary HTML, art, engine JSON, production deployment, APK or AAB is published here.

Inputs (immutable):
- Exact R4: c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743
- ChatGPT private 11-minion visual pilot: 2e15a541f21d24c1ea640fa6265fb512bea3c14e46eefa37ba95513cd2e2fb4f
- Dot's 18-minion candidate including the subsequent M41/M49 coordinate changes: 54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8

Dot's exact private file was independently reconstructed from the public QA recipes (effect-owners-0725, desktop-rehearsal-0735, shared-lib-0744, lane-tempo-0741, contact-muzzle-0739, master-rehearsal-0747/0758, file-and-peer-gates-0801 and m41-m49-materialized-0811). Thirteen SHA pins, including the four isolated 0758 group results, matched the published values. The local file is 121581009 bytes, mode 0600.

Run `python3 merge.py PRIVATE_R4 PRIVATE_GPT PRIVATE_DOT NEW_PRIVATE_OUTPUT`. The actual merged SHA-256 is **3da12a83440011eedcba421002d7517423d69f3a9f79bd569cfcb7cd4eb954de**, 121624364 bytes, mode 0600. Shell/tag bytes identical, four changed inline script bodies (zero-based 9,29,32,33), all four Node syntax checks passed, 112 other scripts identical to R4. Two shared script bodies have 7+2 and 8+36 nonoverlapping line edits, order-independent and exact reverse projections to both parents. Both original whole input files are preserved. SHA pins reject unexpected inputs.

Scope: 27 distinct minions across the two candidate sets, not 27 completed visual acceptances. No automatic promotion.

Actual combined-source checks:
- Reused gpt-union-0805/extract.py and parity.cjs on the materialized merged file. 37 rig mesh/index/meta/items comparisons, 35520 exact pose comparisons and 120 CPU raster+coordinate comparisons matched the pinned individual/current visual candidates. Controlled mock image/Canvas host, no normal battle.
- `node m36-cache.cjs PRIVATE_DOT PRIVATE_COMBINED`: 18 controlled M36/cache cases in both directions plus ghost/no-CPU-publish checks. Old hold/resize traces match. New normal/special phase edges refresh when budget allows; a full budget preserves the old visible raster and aligned muzzle, followed by a fresh bake when capacity returns. Synthetic patch texture, real extracted CPU raster functions.
- All 14 protected source ranges previously listed in master-rehearsal-0758/compose.py (roster, spell tables, damage captions, graves, attack/damage authority, palettes and others) match R4 byte-for-byte. This does not prove all mechanics equal.

Remaining: native full-game sweep of all 59, real combat/online including actual peer visibility, 9-mode/25-spell regressions, physical Realme C55 frame time and memory, user visual acceptance. The two sets' previously controlled tests do not substitute for these gates. Roll back by retaining either pinned parent or exact R4. No new package or live release.
