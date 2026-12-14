# V328 private touch source gate
Latest materialized stable QA HTML remains `54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8`. This commit ships recipes only. No new game HTML written, no Play, browser bypass or Android/full match claim.

Three narrow and disjoint changes:
1. Reject finite-position misses outside the logical canvas before attempting an armed spell; inclusive x=0/W edge behavior unchanged. Before, controlled out-of-canvas drop spent a cooldown by clamping.
2. Convert the bottom HUD threshold to logical canvas coordinates; the fallback third-lane tap no longer disagrees with drag at scale .85.
3. Allow a noncanceled release to contribute actual finite displacement from the start if no intermediate movement event crossed the existing seven-pixel threshold. Copied/cancel/blur/paused/outside paths still cannot play a card; invalid outside release may show the existing invalid-drop notice.

`python3 build.py "$BASE"` validates the first two independently (`630277a5d8b39ef16e847e4a8b51d0bce0dc158645fddd866de0e4f7e24d5d09`).
`python3 merge.py "$BASE"` validates the exact joined virtual source SHA `aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd`, 121,581,381 bytes, one affected complete script parses and reverse gives exact base. Optional `--stdout` produces private output bytes for test piping only. 
- `python3 merge.py "$BASE" --stdout | node merged-hud.cjs "$BASE"`: 24 baseline/candidate fixture rows, 740/800, .85/1/1.25, touch/mouse, two spell slots. One legal cast despite duplicate delivery; canceled, waiting or out-of-field gestures spend nothing. Actual combined handlers, mock Canvas/DOM and logical bounds.
- `python3 merge.py "$BASE" --stdout | node drag.cjs /dev/stdin`: 72 combined release/cancel cases at two widths and CSS scale 1/.75, eight formerly missed legal releases restored, no doubled play. Source test only; Android coalescing/CSS hit delivery not observed.
- Separate candidate isolation: visibility changes can save local progress before end of match. Any future phone acceptance must use isolated account/origin, not current save; no Android/browser acceptance.
- A09 offline sourced cord stays connected during pull, ≤0.515 CSS px gap in 288 deterministic samples; no retouch. M49 extremely close chain atlas can extend beyond the confirmed point despite correct damage. Rendering fallback experiment held pending native readability; not in the three-guard candidate.
