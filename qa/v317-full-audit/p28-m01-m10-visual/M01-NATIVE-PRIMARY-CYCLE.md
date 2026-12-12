# M01 Yan Yana: native painted primary hit cycle – controlled stock QA only

Exact source HTML SHA-256 `bb5644046840fb34c8e6b80e56da323f2a600efae54ccd616020b8229d93eef9`. Controlled native Canvas/forced 2D with matching unmodified stats, genuine stock M01 placement/spawn and 40 ms engine steps on 740×360 lane 1 and 800×360 lane 3. Test observer reads actual native body paint and exact synchronous impact/HP before and after; no product source/art change, not a full natural match. Actor/cast IDs are test-local WeakMap IDs only.

| Width | Recorded enemy rear → target | K1 Wind | K2 Primary contact | K3 First REC |
|---|---|---|---|---|
| 740 | 3 → 1 | frame 73, 12.92 s, phase 1 | frame 81, 13.24 s, phase 2, HP 33→25 | frame 82, 13.28 s, phase 3 |
| 800 | 7 → 5 | frame 73, 12.92 s, phase 1 | frame 81, 13.24 s, phase 2, HP 33→25 | frame 82, 13.28 s, phase 3 |

Immutable cast ID 2 per fixture remained the same on K1/K2/K3. Only damage matching exact actor and target within synchronous original `AF285_DEFS.af37_kilicli_asker.impact` qualifies as primary; normal/deferred partner damage does not. K1/K2 visible bake age was 40 ms in both captures, K3 0 ms: actual visible pixels and anchors use the loaded matrix, not requested current-tick matrix. If an animation change needs current-tick visual coincidence, measure that explicitly rather than treating these cached paints as input clock.

Separate W2-blocked front actor (UID 4/8) at 13.60 s is **not** this rear cast; its 14.08 s native impact callback logged no synchronous primary HP loss. At 13.36 s the same front actor had delayed partner damage from the earlier cycle, not a front-primary receipt. Never transfer these rear poses or measured anchors to that front actor unless a separate same-cast positive fixture and visibly appropriate local anchors verify the new case.

QA file only. No atlas/FBX change, art acceptance, confirmed root cause for front cast absence, live or Android claim. Rollback: revert the single documentation commit.
