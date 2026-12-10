# V320 Dark Passage idle cache through six short entries/reentries

Exact stock `585578e4…` vs unchanged route-only QA candidate `73a997fb…`, readback in raw output. Chromium 142 Canvas 740×360, local offline guest. Each independent browser ran the same-document sequence rotation 0→1→2→0→1→2 and clicked actual exit/confirm after the fixed first-scene observation; no boss spawned and no complete match was repeated. Unlock/rotation seeded only in disposable guest profile. Per-sample forced JS GC; a WeakMap identifies actual cached Image object identities without holding them strongly. One document reported at every exit.

- Stock 0/0/0/0/0/0 idle keys because these matches quit before spawning. Candidate 1/2/3/3/3/3. All candidate idle images are complete; after the third transition every key retains exactly the same Image identity through subsequent exits/reentries, with no replacement/deletion in the observed sequence.
- Candidate post-GC JS heap warm checkpoint after cycle 3 to after cycle 6: 64,561,060 → 64,812,948 B (+251,888 B); independent stock control 65,240,368 → 65,464,496 B (+224,128 B). CDP listener counts rise +10 and +8 respectively in this short warm window; shared positive drift is **not explained** by image identities and is not proof of no leak. Single sample per scenario, insufficient for significant size comparisons.
- This tests image-cache lifetime and bounded key count, not decoded backing residency, GPU allocation, Android RSS/PSS or Realme C55. No production change, prewarm change or new runtime threshold. The earlier separate first-boss tests remain the visual acceptance.

[Runner](probe-v320-dark-atlas-cache-transition.py) · [Stock raw](dark-cache-transition-stock.json) · [Candidate raw](dark-cache-transition-candidate.json)
