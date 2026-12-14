# V328 P0 · 800×360 render-only 30/60/120 s
Exact R4 base: c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743. Nine templates were collected from actual local bot combat, then copied into a fixed draw-only scene. Chromium software 2D, 800×360, simulation stopped; one continuous run per count. The 30/60/120 values are cumulative windows from that run, not three independent runs.

| Entities | rAF/s 30 / 60 / 120 | frame p95 ms 30 / 60 / 120 | draw p95 ms 30 / 60 / 120 | body draw mean ms/frame (120 s) |
|---:|---|---|---|---:|
| 10 | 59.84 / 59.82 / 59.91 | 16.8 / 16.8 / 16.8 | 2.5 / 2.4 / 2.4 | 0.736 |
| 20 | 59.97 / 59.94 / 59.92 | 16.7 / 16.7 / 16.7 | 2.5 / 2.8 / 2.7 | 1.240 |
| 30 | 59.90 / 59.92 / 59.94 | 16.8 / 16.8 / 16.8 | 3.1 / 3.1 / 3.0 | 1.630 |
| 50 | incomplete | incomplete | incomplete | incomplete |

Browser renderer crashed in the fourth phase before producing a 50-entity report. No cause inferred: discriminate sustained-session state/memory, software-renderer failure and in-game state with a fresh one-count rerun (`stress-select.py ... --loads 50 --seconds 120`), retain the old 6 s pilot separately. The 10/20/30 windows had zero draw/tick errors. CDP main-thread CPU time 27.25 / 41.50 / 47.71 s per 120 s. JS heap before→after MB 114.81→103.27 / 103.27→107.36 / 107.36→101.18; these are endpoints, not device RAM or proof of absent leaks. Among instrumented drawing sections, body calls were largest (shadow at 30: 0.092 ms/frame, background 0.079). This does not prove the end-to-end stutter root cause, GPU utilization, or a Realme C55 result. No rendering quality reduced, no game edit.

Raw SHA-256 10 `8f1e3d0c64f4177d6fb05223fa937e29e0340fdf6c21543ee3c49f4c2d1117a8`, 20 `9753009bdd2f7d3efc79028c8c3074dc041f2ac257faf40bcd8a47b81544f6cc`, 30 `b9b21b593ef72f34d562fdc686c968462cda592c4681831493452bc781d88e13`, interrupted outer log `3afd8d0d5e2891f7d670684e430c3c527618ab329478111ae4d416a53d1b781c`. Private frames/HTML are not uploaded.

M53 exact-source audit corrected the earlier intake note: `afM53PostImpactOwners` is present at both emit and renderer in exact R4. Do not reapply the isolated patch. Native two-target wrong-first check remains open.
