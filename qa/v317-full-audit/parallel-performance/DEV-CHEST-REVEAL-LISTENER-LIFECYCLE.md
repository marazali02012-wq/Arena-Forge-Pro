# Restored chest/reward reveal: replacement must dispose stale listener

Exact restored old-opening DEV stock `556fbd30d24e5ad427c405631aba9fd501e20313dc3f6789dc5d3d63104ed269`; exact isolated candidate `0afefdefa8eb968532fd1e7deeb758aef74cae1b0047e994658e632654ac94eb`, +109 HTML bytes. Root cause: stock replaces old #chestRevealBackdrop with DOM remove alone, skipping the old reveal's existing normal close routine. The retained doc keydown callback closes over old backdrop. Two unique guarded edits attach current existing disposer to its own backdrop and invoke old disposer on replacement; fall back to DOM remove for foreign markup. Exact reverse restores input; code from afOpenBattleChest onward byte-identical. Art source bytes, CSS, stage getBoundingClientRect, card delays, focus, and rewards untouched.

740×360 and 800×360 isolated Chromium guest, stock and candidate (4 completed rows). A real small chest opened through the UI (250→325 credits, one chest count, purchased neither; the seeded test slot cleared). The original daily claim entry was then invoked by the test harness before closing the chest overlay (325→425 test credits, chest count unchanged); normal pointer is blocked by the overlay, so this is a controlled overlap, not evidence of a standard user path. Both real routines wrote only the disposable browser profile. Four direct reveal supersessions after the real routines did not modify rewards.

| At both widths | Stock | Candidate |
|---|---:|---:|
| Listener count after chest then daily | 1→2 | 1→1 |
| Listener count after four further supersessions | 6 | 1 |
| After current Continue | 5 leftovers | 0 |
| After actual Escape with overlay / backdrop close | 0 / 0 | 0 / 0 |

Both retained exact original opened AFQ small chest art (287×315, source exact match to AFQChestArt), one shown drawer at time, no extra payment or page errors. The earlier fixture failure was from requiring Escape with **no** current modal to necessarily drain stock orphans (global key dispatch can block it): raw corrected runner tests normal Escape with an actual overlay and does not treat inactive Escape as cleanup. No total RAM/PSS claim, no live/Play/G14 changes. If composited into latest DEV, repeat mixed reward flow with reversibility and matching older animation; restore prior hashed bytes to revert. This candidate is QA only until integration review.

[Applicator](apply-dev-chest-disposer.py) · [Runner](probe-dev-chest-disposer.py) · [Raw](dev-chest-disposer-raw.json) · [Private Drive backup](https://drive.google.com/file/d/1xZzeQdePcfb5dbo4K8i9-mMnInD-f3dg/view), 7507 B, owner-only verified SHA-256 `3131c0ac85f21b1845f63575d728e535fa57edb049ded26efc680335ac73b6e2`.
