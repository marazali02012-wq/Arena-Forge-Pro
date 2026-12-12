"""Exact stock integration static gates. No asset copies or source output."""
import hashlib,json,sys
from pathlib import Path
def sha(raw):return hashlib.sha256(raw).hexdigest()
raw=Path(sys.argv[1]).read_bytes()
assert sha(raw)=='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
pins={
 'G02_tick_owns_sort':b'af222T0=performance.now();\n  // Keep the legacy x ordering at simulation entry, independent of drawing.\n  units.sort((a,b)=>a.x-b.x);',
 'G02_draw_sorts_copy':b'drawFallenUnits(dt);const af320Order=units.slice().sort(',
 'G03_body_copy':b'af320BodyOrder=af320Order.slice();af320BodyOrder[i-1]=boss;af320BodyOrder[i]=m;',
 'G05_sink_anchor':b'top:lift*px+(candidateAtlas.anchor-b[1])*cs*(1-candidateAtlas.sink)',
 'G06_grip_in_queue':b'outline,!!(st.P.bulkGrip||st.P.m03Grip));',
 'G06_canvas_fallback':b'if(q.grip){try{parts=af317BowCanvas(ctx,q.K,q.M,q.V,q.alpha,q.flash,q.outline,lowCanvas);}catch(_){}}if(!parts)draw2D',
 'G07_paw_top':b'top: y - y0 - (pawWalk ? 67/3 : top) * scale',
 'G08_keep_valid_grave':b'!u.isCommander&&!u.isBarrier&&!(u.hp<=0&&af311UsesGrave(u))&&u.x>=.99',
 'G09_hud_obstacles':b'obstacles=combatTexts.length?afG09NumberObstacles():afV320CaptionRects;',
 'G09_no_slot_hide':b'if(!best)return null; // exceptionally dense frames: hide only a label for this frame, not its damage/event'
}
assert all(raw.count(a)==1 for a in pins.values())
assert raw.count(b'units.sort((a,b)=>a.x-b.x);')==1
# Source-level lead, not the historical lower-lane HP root cause.
p=raw.count(b'Math.floor(Math.abs(u.phase||0)*10)%2')
assert p==2
out={k:sha(a) for k,a in pins.items()}
print(json.dumps({'stock_sha':sha(raw),'anchor_hashes':out,'cosmetic_phase_tie_breaks_remaining':p,'scope':'static integration/provenance only; no rendering, match, or hypothesis acceptance'},indent=2))
