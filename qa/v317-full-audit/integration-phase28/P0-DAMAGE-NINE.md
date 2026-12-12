# P0 damage sink and projectile regression on the exact nine-fix candidate

HTML SHA-256 79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73, reference d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b.
Actual extracted damage sink, secondary damage, shell, shot enqueue/update and relevant card/target functions are byte identical to the reference. Node VM source tests passed:
- 1368 normal hit sink cases (57 non-shell roster IDs, two teams, three lanes, four controlled incoming damage factors); no negative HP, exact primary credit and overkill limit, no repeated damage event on dead target.
- 798 projectile flight cases, including early flight, death, removal, lane change, buried, captured and airborne targets; no premature or repeated impact.
- 228 melee out-of-range cases; 42 area damage cases; 24 shell unit-impact cases for the two artillery IDs, including portalOnly collateral multiplier. Friend and different-lane entities preserved in tested area cases.
- Total 2460 cases. Synthetic units; incoming armor/passive calculations, special skill effects, arrow defense, onHit, portal splash and rendering are stubbed. Not a full attack execution, special skill acceptance, natural match or visual test.
- Private Drive QA archive Arena_Faz28_P0_Hasar_Isabet_QA.zip, 3203 bytes, SHA256 af91d0b3c100f11d75d83de929b605184ce1b4cb2454d06c1ea81d78e5c92be1, local CRC and Drive readback passed. Reproduce: node damage-nine.cjs NINE.html STOCK.html. Includes executable script and result.
- Agent 4 delivery cd99853a951fc7d4e4c9b7abe74c1df2a001ab69: exact nine-fix candidate Sefer 740/800 natural loss/retry/win passed, Echo partial wave progression only. No new gameplay patch. Full specification reread and full visual/device gates still open. Main/shared/live/Play unchanged.
