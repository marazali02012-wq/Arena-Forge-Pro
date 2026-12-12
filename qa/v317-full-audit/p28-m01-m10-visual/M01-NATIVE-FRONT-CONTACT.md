# M01 front: native controlled primary hit vs stock Kehribar

Source HTML SHA-256 `bb5644046840fb34c8e6b80e56da323f2a600efae54ccd616020b8229d93eef9`; observer SHA-256 `2e00e87e062ded55c1349f5ed0a3902a8fe1789f549a8e04deaeff4974b3d26d`. Actual stock native Canvas, both widths, enemy cloneSide +.85 (drawn second/front), 40 ms steps in local Arena with controlled placements via genuine M01 formation at requested x=.75 and stock single Kehribar at .25. No forced HP, target selection, contact phase, or product/animation change. Initial Kehribar native arena HP196, M01 both HP56, zero JS/tick errors. This controlled sequence is not the prior 13.60s equal-squad stock sequence and not a natural full match.

| Viewport | Exact role/pair | K1 wind | K2 synchronous primary hit | K3 first REC |
|---|---|---|---|---|
| 740×360 lane 1 | front QA3, partner QA2, target QA1 | F111 14.44 s; phase1, rear covered 57.3% | F117 14.68 s; phase2, HP156→150; 50.0% | F118 14.72 s; phase3, 49.0% |
| 800×360 lane 3 | front QA6, partner QA5, target QA4 | F111 14.44 s; phase1, rear covered 68.5% | F117 14.68 s; phase2, HP156→150; 66.7% | F118 14.72 s; phase3, 67.3% |

Rear coverage is alpha≥128 on mutually registered same-frame masked native paints. Both visible M01s had equal world x .47721 at primary; target x .41220, same lane, alive and in range, selected partner HP3 and nonbusy, no stun. Per-run observer token cast2 is stable across all three frames. At each K1/K2 actual raster cached matrix was 40 ms older than event time, K3 fresh; this is visibly painted stock geometry, not assumed zero-latency hit-pose alignment.

Authoring note: this is a valid front stock reference for new phase-by-phase layered art, not W2 approval. Use frame-specific grips and preserved leg/foot positions for this exact controlled fixture rather than reusing rear or 13.60 references. Example normalized 800 stock sword grip x changes −.055→+.114→+.141; visible anchor is not a single fixed point throughout. Preserve time, HP, position and partner eligibility in any later art-only change. 2-team × 3-lane, natural independent visual and physical Android acceptance remain open.

QA only. No atlas/FBX change, temporary effect, W1/W2 installation, main/live promotion, or Play upload. Rollback by reverting this single QA document commit.
