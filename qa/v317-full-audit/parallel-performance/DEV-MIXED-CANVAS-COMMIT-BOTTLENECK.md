# DEV mixed Canvas bottleneck attribution

Pinned exact G06 shared-development HTML SHA256 `c5c6bc98499926379536bb054fef7d755637fdf150f8ad5eae96e6d9accafd49`; Chromium default renderer 800×360 offline. Same process and battle between pure 24-A01 → mix 18-A01/6-classic warriors → pure again. 600ms transition warm-up and 1.25s trace window; controlled unit x/phase, uses actual battle draw, no asset/filter/state-selection edits and no force renderer. Short diagnostic, not a natural match or standalone FPS acceptance. No browser overlap during capture.

| Trace slice | RAF/s | RAF P95 | Canvas resource CPU commit, median per event | Canvas resource total wall/thread CPU | Canvas resource events |
|---|---:|---:|---:|---:|---:|
| Pure A01 | 56.85 | 16.7 ms | 7.29 ms | 538.46 / 517.37 ms | 73 |
| Mixed | 7.59 | 150.1 ms | 126.52 ms | 1274.69 / 1275.29 ms | 10 |
| Return pure | 58.40 | 16.8 ms | 7.59 ms | 557.76 / 550.69 ms | 73 |

Largest traced stage is renderer-main `CanvasResourceProviderSharedImage::ProduceCanvasResource`, nested inside layer update/commit. Median column is wall time per event; mixed aggregate thread CPU essentially equals wall, arguing against external descheduling as the dominant reason in this sample. Immediate recovery after restoring pure inputs in the same process and no sustained generation/GC queue support renderer-path causation. This is software Canvas in this environment, not proof of identical hardware GPU or physical Android cause.

Skia `drawRect`: ~526.8 ms inclusive in mixed slice versus 15.1 / 17.8 ms pure/return. Main `FunctionCall` ~35.8 ms total in mixed sample; it does not dominate this 1.25s window. These are nested totals, not additive; drawRect is inside raster path and does not itself identify the game-level rectangle, layer, paint, filter, or sprite source. Do not treat common low mixed throughput as regression caused by A01 walk32. Before altering fallback, isolate CPU skin and rigid draw paths by primitive state counts and preserve exact pixels. No game assets or mechanics changed.

[Runner](profile-mixed-canvas-cdp.py) · [Summary raw](mixed-canvas-cdp-raw.json).
