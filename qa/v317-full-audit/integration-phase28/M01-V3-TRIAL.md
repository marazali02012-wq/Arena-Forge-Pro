# M01 V3 compatibility — isolated trial, not promoted

Agent source: fea829ee0c32be5ada62b46368e1251e7a59c828; apply-v3.py blob b10c6bba5dc4eea489fa61b5facc96bd56fa5e07.
- Base d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b; standalone V3 1347c016f28520b7bf8cb04e5c398020544728da2fbe8b6ef35d479ce1a9c436 reproduced exactly.
- Eight-fix prior a0ebe7da927b7ad358116b6f4578a3f4b0cf4da50bdd8539b38d85d53eca352d remains unchanged.
- Trial d8f36d5179bf15a0f573a1e295f6954dc88b6cb7ba2fdac26df078d247b38b37, 87516812 bytes.
- Initial whole-script equality gate correctly rejected script 33 because the season renderer already differed. Identified exactly four existing season edits in that script (merge_season.py blob 6f783454106147faf124104b855c4e9a61d659d2); motion anchor is separate. Applying those exact season edits to both stock and standalone script 33 reproduced the prior and trial scripts byte for byte. No unexplained change.
- 116 scripts, only indexes 29 and 33 changed; Node syntax checks passed; reversing V3 edits restores the eight-fix prior exactly.
- Actual extracted depth-step function, synthetic coordinates: 8/8 (stance, attack, blend weight, stop, long dt, large displacement, direction, scale; X preserved).
- Existing online, weekly/achievement, trophy receipt and campaign source regressions all exit 0. Only exact input hash changed in three pinned tests; assertions preserved. Sefer loss [40,35,45], win [282,100,120]; wallet 572.
- Private QA archive Arena_Faz28_M01_V3_Uyum_QA.zip, 12574 bytes, SHA256 31dd48e46182900f36b794ee00e2fd96a36b3d2b3e4e83c558554fdfaf7acf0a, CRC and Drive readback verified. Contains tested builder (Git blob 23b7a59d5d7762edb0183c9c7ee6d4b9158f6893), season dependency, result, regression scripts/logs. Private link omitted from public repository.
- V3 trial NOT promoted, no new rendered comparison, no M01 full acceptance, no M02. Same-frame silhouette issue remains. No natural match, physical Android or release approval. Shared, main, live and Play untouched. Central tracker unchanged (single coordinator writer).
- R1.2 META-TEST, DELTA-DEBUG, DISTANCE-STRIDE kernel, REGRESSION-GATE. Full specification reread not completed this turn.
