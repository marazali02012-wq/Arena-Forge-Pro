# V320 Dark Passage: remaining rotation acceptance (offline Canvas)
Exact stock SHA-256 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`; unchanged exact guarded candidate `73a997fb1a114324790cf45c6dbc6a55eb4bb1772a602bd4683f81e679abd07b`. This commit is QA only; baseline global prewarm untouched. Chromium 142 software Canvas, offline guest accounts, isolated unlock/rotation fixture, actual clock with legal drag-input actions and no forced spawn/time. Pixel crops and logs cover first visual scope only, not full match outcomes or performance.

| Route | Viewport | Stock first rendered art | Delay to correct atlas | Candidate first art |
|---|---|---|---:|---|
| Uçurum Ejderi | 740×360 | golem | 111.2 ms | Uçurum Ejderi |
| Uçurum Ejderi | 800×360 | golem | 80.1 ms | Uçurum Ejderi |
| Boşluk İmparatoru | 740×360 | golem | 72.8 ms | Boşluk İmparatoru |
| Boşluk İmparatoru | 800×360 | golem | 64.3 ms | Boşluk İmparatoru |

All 8 natural matches reached one correctly keyed scheduled boss, within 45.002–45.015 simulated seconds. Stock wrong-body positive controls 4/4; candidate correct authored idle texture without golem fallback 4/4 and zero recorded page errors. Candidate atlas request/decode recorded ready at fixed first battle sample; first visual uses authored idle, not a claim about normalized rig. Full first Canvas sheets were visually checked; natural input cadence produced different lanes and board state, so this is boss identity comparison, not pixel equality or runtime benchmarking. Do not infer Android/WebView83 or physical C55 readiness. This is separate from global prewarm removal (not passed). Run first rotation tests from the preceding report, not as part of this rerun.

Local raw JSON read back byte-for-byte for all 4 run files: [r1 stock](dark-r1-stock-natural.json), [r1 candidate](dark-r1-candidate-natural.json), [r2 stock](dark-r2-stock-natural.json), [r2 candidate](dark-r2-candidate-natural.json). [Runner](probe-v320-dark-other-rotations.py). Private Drive owner-only ZIP: [screens/runner/raw](https://drive.google.com/file/d/1tuyVISOyIonMtBlUcIfrvFpqRGD7ShHo/view), 12810111 bytes, matched SHA-256 `8d6221cc869009e38916eeb81714aacecfb6f3365d51759c17e5912402eade17`. No integration or release.
