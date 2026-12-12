# P0 targeting and attack gate regression on exact nine-fix candidate

Source SHA-256 79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73. Reference SHA-256 d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b.
Ran the actual extracted source functions under Node VM twice, both successful. Extracted targeting, range, card-role and wind-up code is byte-identical to the exact reference.
- 59 unique roster IDs, both teams, three lanes.
- 4248 target-retention cases; 2478 attack-entry guard cases; 2832 special-target predicate cases; 354 wind-up/retarget sequences; 354 strike-range cases.
- Dead target bypass mutation caught in one explicit negative control.
- Test uses synthetic units and stub group count. The attack-entry function is intentionally truncated before actual damage execution. No assertion of full attack execution, real matches or visual acceptance.
- Private Drive archive Arena_Faz28_P0_Hedef_Saldiri_QA.zip, 2824 bytes, SHA-256 d06cbe6ef6b8daefdba02546f31c85ef2d6f6a875ab77edf7b298c8cd20da2ed; CRC and Drive readback confirmed. Includes target-nine.cjs and result.json. Reproduce: node target-nine.cjs NINE.html STOCK.html.
- Source-only META-TEST / RED-TEST regression. No game source modifications. New P0 integration delivery not found in tracker at check time; exact nine-fix candidate remains pinned. Complete specification reread, full attack/damage execution, natural matches and physical Android tests still open.
