# V328 event visual anchors follow-up
Private R4 input SHA-256: c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743. No private source payload/art/HTML stored here. All tests are controlled source, not full matches, Android or visual acceptance. Do not use output as a release package or ship as a combined game.

| ID | Reproduced issue | Candidate SHA-256 | Controlled tests |
|---|---|---|---|
| M25 | Forge cue was dragged by an unrelated nearby actor; forge now stays at its cast position, including on mirrored draw | 3fef8579c854979e801b3f4ff48294a41af4b96ce3805f9a1c5795b1099b55c8 | 48 paired; hits, burn and buffs identical |
| M49 | Chain endpoint used pre-impact target position; now uses confirmed local receipt only | 409d2d527c91a773a39d2688f3c63aa109d9273fb308cee0d9a2cb28174f3b02 | 432 paired + 24 identity/expiry/mirror controls; no damage, root or wire change |
| M55 | Status icons painted on currently hidden captive; now suppressed while captured and return if still active after release | f7a6fbabe3830a5bd25a7780d2c955eddd1a6bf712160eb0284113a12c1cf106 | 108; active field and other marks unchanged |

Local usage: `node m25/forge.cjs "$R4"`, `node m49/chain.cjs "$R4"`, `node m49/integrity.cjs "$R4"`. The M49 integrity recipe can emit a private candidate with `--write` from a private working directory, and checks reversal to the exact input digest. M55: `python3 m55/guard.py "$R4" "$R4" > "$PRIVATE/qa.html"`, extract original via `python3 m55/extract.py "$R4"`, extract candidate with `python3 m55/extract.py "$PRIVATE/qa.html" <candidate-sha>`, and pass both outputs as separate arguments to `node m55/trace.cjs`. Guard validates exact reverse. M25 recipe also asserts exact reverse.

M29 separate RED: 36/60 controlled cases reproduce stale mirrored victim vine after death, lane exit or status removal (up to 0.60 s configured cue length); no damage repro or patch. M19 lane-crossing visual cue mismatch only controlled lane mutations; natural reachability and camera behavior not verified; no change here.
