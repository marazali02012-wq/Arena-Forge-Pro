"""Apply only the first-battle presentation fix to the verified V315 input."""
import hashlib
from pathlib import Path
import sys
src, dst = map(Path, sys.argv[1:])
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == "5b349c25ea66fa10a1c2674cc894f0e33e772df7be889b282749c6bc5f838230"
s = raw.decode("utf-8")
def once(before, after):
    global s
    assert s.count(before) == 1, repr(before)
    s = s.replace(before, after, 1)
# WebView 83 ignores inset; explicit offsets also cover the diagonal highlight.
once(".af332-vs{position:fixed;inset:0;", ".af332-vs{position:fixed;top:0;right:0;bottom:0;left:0;")
once(".af332-vs.af39-vs::before{content:\"\";position:absolute;inset:0;", ".af332-vs.af39-vs::before{content:\"\";position:absolute;top:0;right:0;bottom:0;left:0;")
# Keep character art and layout but don't paint a dark empty panel before its text/portraits.
once(".af332-vs.is-out{opacity:0;transition:opacity .25s;}", "#af332Vs>*,#af332Vs .af39-vsPor{animation:none;}")
once("window.__AFPBattleSceneFrameReady=false;stage.classList.add('afp-entry-wait');",
     "window.__AFPBattleSceneFrameReady=false;window.__AFPBattleSceneArtReady=false;stage.classList.add('afp-entry-wait');")
once("    af203DrawField();\n    window.__AFPBattleSceneFrameReady=true;",
     "    af203DrawField();\n    window.__AFPBattleSceneArtReady=true;window.__AFPBattleSceneFrameReady=true;")
once("ctx.drawImage(battlefieldCacheCanvas,0,0,W,H);if(playing){window.__AFPBattleSceneFrameReady=true;",
     "ctx.drawImage(battlefieldCacheCanvas,0,0,W,H);if(playing){window.__AFPBattleSceneArtReady=true;window.__AFPBattleSceneFrameReady=true;")
once("  drawAFPortalBattlefield(true);\n  if(playing){window.__AFPBattleSceneFrameReady=true;",
     "  drawAFPortalBattlefield(true);\n  if(playing){window.__AFPBattleSceneArtReady=true;window.__AFPBattleSceneFrameReady=true;")
once("let done=false,af366Faded=false;const af366Fade=()=>{if(af366Faded)return;af366Faded=true;ov.classList.add('is-out');setTimeout(()=>{ov.remove();},260);};",
     "let done=false,af366Faded=false;const af366Fade=()=>{if(af366Faded)return;af366Faded=true;ov.remove();};")
once("if((pl&&window.__AFPBattleSceneFrameReady&&af366Fr>=2)||performance.now()-af366T>3200)",
     "if((pl&&window.__AFPBattleSceneArtReady&&af366Fr>=2)||performance.now()-af366T>3200)")
# The same unsupported shorthand collapsed the entire legacy battle HUD.
once("#hud{position:absolute;inset:0;", "#hud{position:absolute;top:0;right:0;bottom:0;left:0;")
once("#hud #duelHeader .duelScore{position:absolute!important;inset:0!important;",
     "#hud #duelHeader .duelScore{position:absolute!important;top:0!important;right:0!important;bottom:0!important;left:0!important;")
out=s.encode()
dst.write_bytes(out)
print(hashlib.sha256(out).hexdigest())
