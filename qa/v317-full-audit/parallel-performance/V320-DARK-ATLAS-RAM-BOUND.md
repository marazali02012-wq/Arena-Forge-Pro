# Dark first-frame candidate: bounded image-cache RAM exposure

Read-only check on exact stock V320 SHA-256 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777` and QA candidate `73a997fb1a114324790cf45c6dbc6a55eb4bb1772a602bd4683f81e679abd07b` (verified in natural route probe). Candidate adds request timing only, not assets. `af263BossImg` looks up a single document-lifetime `AF263_BOSS_IMG[id+'|'+state]` before creating one HTMLImage; there is no per-match allocation on a warm key, and no observed removal site in exact stock. Candidate makes only the current eligible offline-match idle state request earlier. Never flush the cache before drawing as a RAM fix: this reopens the wrong-art gate. Different routes/Android WebView not assessed here.

Pillow read the actual decoded WebP headers after extracting the JSON under `<script id="AFP263_BOSS_ART">` from the verified HTML:

| Idle key suffix | Encoded file payload | Width × height | One nominal RGBA backing |
|---|---:|---|---:|
| boss_kullerin_hukumdari | 115018 B | 768×384 | 1179648 B |
| boss_ucurum_ejderi | 133104 B | 768×384 | 1179648 B |
| boss_bosluk_imparatoru | 243556 B | 768×384 | 1179648 B |

One newly advanced idle sheet = 1.125 MiB nominal RGBA pixels; exhaustive all-three inventory = 3.375 MiB for these idle pixels. These are size/unique-key bounds, **not** renderer RSS, JS heap, driver upload, color/decode scratch, GPU-memory bounds, proof that backing persists, or a physical C55 measurement. Actual retained memory after exit can differ; no inference from `complete` to renderer allocation. Next runtime comparison: match each key across repeated entries in one document, verify same Image identity and bounded count after warm-up, sample browser renderer and app PSS independently, and pair refresh with one visible first-frame seal. Full 10-match physical Android remains open. No source or candidate optimization change.
