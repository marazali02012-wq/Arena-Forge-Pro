# Mixed Canvas: exact classic filter+shadow replay

Pinned exact shared DEV SHA `c5c6bc98499926379536bb054fef7d755637fdf150f8ad5eae96e6d9accafd49`. Browser runner captures 12 actual 512×256 classic rig drawImage calls from the live composed mixed case before replay. Separate 1200×540 same-transform offscreen raster, same crop, colors, shadow and render state, first 12 commands in order. Software Canvas color conversion/compositing plus synchronous pixel flush, no gameplay modified. 7 rotated-order samples per treatment; one source image from these warriors. Exact repeat pixel comparator positive control (0 differences), 14,650 visible RGBA pixels.

| QA-only rendering mode | Median raster+1-pixel flush | Range | Pixels different vs exact |
|---|---:|---:|---:|
| Exact live filter + shadow | 122.7 ms | 118.9–124.2 | 0 on exact repeat |
| Shadow only | 2.1 ms | 1.9–8.8 | 14,041 |
| Filter only | 42.3 ms | 41.5–42.8 | 3,493 |
| Neither | 1.5 ms | 1.3–7.0 | Not measured |
| Pre-baked tint + live shadow | 2.1 ms | 1.8–2.1 | 13,093 |

Pre-tinted sheet bake ~1.4 ms one time but failure: max observed channel delta 255 and mean maximum-channel delta 25.4 on changed pixels. No proxy disabling filter/shadow and no palette/outline substitution accepted. Strong nonlinear combined cost in software renderer; subtraction is not per-filter exclusive time. Comparison is offscreen over transparent pixels, not a full-game visual equality test, native measurement or FPS claim. A full exact-raster cache would need target-space device transform including rotation/subpixel placement, draw order, filter, shadow and color state in its key; moving parts may have low reuse. Probe hit rate and pixel identity before building such a candidate. No changes to playable or production.

[Runner](profile-mixed-canvas-micro.py) · [Raw data](mixed-canvas-filter-shadow-micro-raw.json) · [Actual Canvas trace](DEV-MIXED-CANVAS-COMMIT-BOTTLENECK.md)
