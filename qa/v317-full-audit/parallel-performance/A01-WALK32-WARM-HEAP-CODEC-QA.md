# A01 walk32 warm post-GC and atlas codec follow-up

Same exact pinned prior and walk V2 as [Canvas paired report](A01-WALK32-CANVAS-BACKEND-QA.md), local Chromium software, no render flags. Seven 200 ms warm controlled draws of a re-created logical 24-A01 crowd in one document, post GC (separate browser per input/width). No visual/production change. Four exact input/width rows, zero page errors.

| CSS width | JS used growth over sample 1→7, prior → V2 | Final JS used V2 − prior | Final CDP backing V2 − prior | Separate Blob decode median, prior → V2 | First Blob decode, prior → V2 |
|---|---:|---:|---:|---:|---:|
| 740 | 186,344 → 190,664 B | +49,800 B | +941,625 B | 5.1 → 18.5 ms | 5.5 → 20.5 ms |
| 800 | 178,448 → 196,396 B | +123,200 B | +909,037 B | 9.1 → 29.5 ms | 12.8 → 49.7 ms |

Decode measured only after last heap sample as 5 fresh exact-WebP Blob `createImageBitmap` calls (base64 construction outside interval, no upload, bitmap.close, diagnostics includes browser scheduling). Median and first call are separate from cold page Image request→load. Measured JS/backing is neither decoded pixel consumption nor native RSS/PSS. Both rows show small positive same-document drift; short windows cannot establish absence of leak. Earlier +5.273 MiB concerns nominal decoded RGBA surface, not measured extra app memory. Actual hardware GL path and physical C55 10-match FPS/RAM open.

DEV-only handoff: test both exact inputs on same device and freeze the fixtures. Proposed rollback if V2 alone introduces reproducible corrupt/blank art or OOM/crash, recurring new >100 ms stall, sustained <30 FPS where matched prior maintained ≥30, or draw P95 worsens both ≥20% and ≥2 ms in at least 2 of 3 repeats. Do not attribute the common mixed-rig software bottleneck to this patch. No release decision from browser data alone.

[Raw data](a01-bench-warm-heap-codec-raw.json) · [Private evidence ZIP](https://drive.google.com/file/d/1GfP_ynOCVo9nePOq-cE6jSsUuLJmeDmh/view) 2,197,644 B; ZIP CRC + owner-only Drive SHA verified `29ff822b9ff089fd47c5a2ed046173525570236cef79a7094ce75e6e90e63bcc`.
