# Phase 28 — twelve-patch independent candidate

- Parent HTML: af196cb3808279c67ee2fc7ecacfeb3ed66e47580180dd2af197fa2dcd234832.
- Agent 63f44aaa55b5a5fa2be5197ff7bd85c568cf5601: standalone candidate ba9f4095c57beca223dd006654b6dfac1c5268458d0882411c20575e47ac78f5 reproduced from exact nine-patch base.
- Composed candidate: 6857567ac26df82a1c6f702b8430fa7173b737277eb9ee34a62a05185966dc1c, 87,517,453 bytes.
- Existing guarded melee-slot choice from e815784 remains intact. Only remaining M01 middle-lane crowd-pass cosmetic-phase dependency is replaced with agent stable spawn bit. Non-M01 fallback remains unchanged. Script 33 alone changed versus eleven-patch; syntax and byte-exact rollback passed.
- Actual extracted spawn and spacing functions with controlled position, crowd wait and animation phase: 96/96 baseline phase-dependent choices reproduced; 96/96 candidate stable choices, 96 mirrored pairs, 192 outer-lane parity and 96 other-card parity. Combat callbacks stubbed; not a natural match.
- Prior combined slot/hurt fixture regression passed; 2,460 hit/shot/range cases, 9,558 cleanup cases, 10,266 targeting cases passed on exact new hash. Existing test scripts changed only candidate hash pin; one initial invocation omitted required stock argument, corrected and rerun.
- Private Drive package: 3 parts, each below 30 MB. Local join restored identical HTML; all four remote hashes and sizes verified.
  - Arena-Faz28-OnIki-Yama-01.zip: 22000615 bytes, b7e1a27c3e3497202f970fca4ad1610503bd9eb11e6a2416b1bceaad76046d4d
  - Arena-Faz28-OnIki-Yama-02.zip: 22000615 bytes, bb1b57b9e3ca251eaac96eb46bcf02e363d115af418327576a0582369d6f0507
  - Arena-Faz28-OnIki-Yama-03.zip: 19487505 bytes, 6cb23c96c1a3b7053717dbc3b408ab8088d1f4c9ca85cc5667c717b2c700a352
  - Arena_Faz28_OnIki_Yama_QA.zip: 16405 bytes, 3ac1003471c16b420925f3edd68c5282028bb97a4d0af18e4601948ff7d5b0ee (builder, actual source regression scripts, JSON outputs).
- R1.2/AGENTS/authoritative specification hashes unchanged; relevant rules inspected, full reread not completed. COMBAT-LAB, RED-TEST and regression gate applied at source-fixture scope. No browser rendering or physical device acceptance. Old 88/89 HP case open. Stable spawn bit is runtime-only, authoritative snapshot migration not verified. Existing 2v2 pilot remains separate, pinned to eleven-patch input; no full-engine 2v2 advancement this turn.
- Independent QA branch only. No main, common integration, live or Play update. No release acceptance.
