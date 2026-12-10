# Natural arena → result → Kupa Yolu → home → reentry: current A09 DEV

Pinned shared DEV SHA-256 `b837987d6893b283f7c65cd35db5b783bed51216c685c0e4f23e2e18c54c7c52`. Actual game offline guest, 740×360 Chromium. No reward/clock override, animation change, forced kill or inserted units. Original offline arena start route with network/VS test bypass, then actual pointer drags. Natural loss at elapsed 55.8974 game seconds (10 drag attempts, own portal 0/opponent 5846), visible AFQV DEVAM → Kupa Yolu (verified visible) → real top-band GERİ → active home → second original offline arena start, with actual displayed arena. Previous result-only checkpoint and two legacy-locator misses documented separately.

| Phase | Core tick | Full battle draw | Background draw | RAF handle / display |
|---|---:|---:|---:|---|
| First battle (after entry) | 844 active | 566 active | 566 active | Normal |
| Outcome boundary | 0 inactive | 1 inactive | 1 inactive | Final transition repaint |
| Settled result, 2.2s | 0 | 0 | 0 | 0, previous canvas visible/static behind result |
| Return transition | 0 | 0 | 2 inactive | 0, canvas hidden by Road |
| Settled home, 2.2s | 0 | 0 | 0 | 0, canvas hidden |
| Second entry, ~1.03 game s | 61 active | 62 active | 62 active | Active, canvas visible |

Two expected chest UI refreshes per 2.2s settled result/home; no monitored text-node changes in those settled phases. No leaked battle tick or repeated Canvas drawing shown while inactive. Reentry restored both portals to 39,819, real background, cards and HUD; no page errors. Visual manual readback of 3 real PNGs confirms nonblack result/home/reentry. The unrelated guide text “Portalı yıktın, ilk zaferin!” was shown at home despite this loss; not changed here and not a timer finding. No source change made because no active inactive-battle-loop defect was demonstrated. 800×360, native Android and C55 not claimed.

[Runner](probe-dev-scene-lifecycle.py) · [Raw](dev-scene-lifecycle-a09-740-raw.json) · [Private screenshot/QA ZIP](https://drive.google.com/file/d/1UIIm_z-R--sIfYVqRNABYl3o25nt41LB/view), 1204159 B, ZIP CRC and owner-only Drive SHA-256 verified `44d5dd8d40840399d7d1588f5b5fb712b5f4811766b6cb010bd2ccbcf1834ca9`.
