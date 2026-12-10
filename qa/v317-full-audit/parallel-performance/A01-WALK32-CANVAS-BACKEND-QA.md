# A01 32-frame walk: exact default-renderer paired gate

Tested prior A01 on seven-stack `06fb34214e8a5029ea49b03edecba25033b167719fa2d78a37b4b7810e72efce` vs walk V2 on the same stack `c4e5166092458115ceda139239786023d073c0fefc1f26b1076b1a938a2d238e`. One Chromium 142 process per row, serial (740 control/candidate then 800 control/candidate), offline guest game view, controlled identical 24-A01 three-lane crowd and normalized x motion. Audit uses real game `draw` and logs target minion source Image and crop frame metadata; physics ticking and match time are controlled. Three 2-second warm RAF samples per row. P95 draw is synchronous draw submission, not total GPU or decode duration.

| CSS viewport | RAF rate prior → V2, ranges | RAF P95 prior → V2 | Draw P95 prior → V2 | Walk atlas request→load, prior → V2 |
|---|---|---|---|---|
| 740×360 | 59.01–60.00 → 59.51–60.00/s | 16.7–16.8 → 16.7–16.8 ms | 1.0–1.2 → 0.7–1.4 ms | 87.2 → 86.4 ms |
| 800×360 | 59.51–60.00 → 59.00–60.00/s | 16.7–16.8 → 16.8 ms | 0.6–0.8 → 1.0–1.5 ms | 116.5 → 136.3 ms |

24 wolves rendered (~2,856–2,928 Canvas draws per 2 s), walk frame index reached 7/31 and 960/1920 natural width respectively, zero page errors. First request→load is one cold-page sample per row and includes scheduling, not isolated codec/decode CPU. At 800 the submission P95 and cold observed load are higher, but RAF stayed vsync-limited in this workload. Separate short 18-wolf/6-classic-rig diagnostic achieved only 6.9–8.2 RAF/s in both builds (11–13 samples per row); not a clean performance acceptance or statistically meaningful paired comparison. No hardware or native claim.

Backend evidence: no flag forcing Canvas or WebGL; actual `af321Mode='2d'`/`AF321.hasGL()=false`. One 2×2 feature-probe GL context per page, ANGLE SwiftShader; across pure and mixed workloads, **zero** GL drawArrays/drawElements or texture calls. No hardware GPU device available to this executor, no WebGL performance acceptance; physical Realme C55 and long-war actual FPS still open.

Verified source atlas nominal raw pixels: 960×480 at 218,866 WebP B → 1920×960 at 445,734 B; +226,868 WebP B and +303,236 full HTML B. A decoded 32-bit surface would grow 1.758→7.031 MiB (+5.273 MiB, 4×); not measured RSS/PSS/GPU. Candidate specific draw bypasses previous generic 4×2 HD bitmap step for the 8×4 atlas. No gameplay, quality, prewarm or production change. Do not permanently integrate on this gate alone; independent visuals/foot contacts and native measurements remain open.

[Bench](bench-a01-atlas-backend.py) · [Raw paired data](a01-bench-backend-raw.json).
