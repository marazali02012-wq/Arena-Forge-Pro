#!/usr/bin/env python3
"""Paint the local Toprak Yarıcı travel cue on the exact M06 source chain."""
import argparse
import base64
import hashlib
from pathlib import Path

BASE = "9fd92b4d85e1c1b0785d4dc1fd7b7622bb40147278dc4ea4480ce3112da9d0c0"
ATLAS = "7c617b181646ee198296f9418fbe459fdcac7e5011218612b0b16c12a37fe1ae"

CUE = r"""/* AF310_EARTH_TRAVEL_VISUAL */
const AF310_EARTH='afn_toprak_yarici';
let af310EarthImage;
function af310EarthTravelCue(u,P){
  if(u.team!=='ally'||u._afBattleGhost||P.s!==AF285_CAST||(u._af285TunnelUntil||0)<=elapsed)return;
  if(!af310EarthImage){
    af310EarthImage=new Image();
    af310EarthImage.decoding='async';
    af310EarthImage.src='data:image/webp;base64,__ATLAS__';
  }
  const image=af310EarthImage;
  if(!image.complete||image.naturalWidth!==512||image.naturalHeight!==256)return;
  const p=Math.max(0,Math.min(1,P.p)),frame=Math.min(7,Math.floor(p*8));
  const at=af285At(u.lane,u.x),dir=u.facingDir===-1?-1:1;
  const w=at.px*1.12,h=at.px*.85;
  ctx.save();
  try{
    ctx.globalAlpha*=.9*Math.min(1,.52+p*6,(1-p)*5);
    ctx.translate(at.x-dir*at.px*.14,at.y+2);
    if(dir>0)ctx.scale(-1,1);
    ctx.drawImage(image,(frame%4)*128,Math.floor(frame/4)*128,128,128,-w/2,-h*112/128,w,h);
  }finally{ctx.restore();}
}
"""


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f"Expected one source anchor for {old[:80]!r}")
    return source.replace(old, new, 1)


def patch(source, atlas):
    if hashlib.sha256(source).hexdigest() != BASE:
        raise ValueError("Expected the accepted M06 and canvas resize source")
    if hashlib.sha256(atlas).hexdigest() != ATLAS:
        raise ValueError("Unexpected Earth Splitter travel atlas")
    data = base64.b64encode(atlas).decode("ascii")
    helper = "const af310RamCaptionRects=[];"
    hook = "    if(P&&u.heroType===AF310_CLOUD)af310CloudCue(u,P);"
    edits = [
        (helper, CUE.replace("__ATLAS__", data) + helper),
        (hook, hook + "\n    if(P&&u.heroType===AF310_EARTH)af310EarthTravelCue(u,P);"),
    ]
    result = source.decode("utf-8")
    for old, new in edits:
        result = replace_once(result, old, new)
    back = result
    for old, new in reversed(edits):
        back = replace_once(back, new, old)
    if back.encode("utf-8") != source:
        raise ValueError("Reversing the tunnel cue did not restore the source")
    return result.encode("utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("atlas", type=Path)
    parser.add_argument("output", type=Path)
    paths = parser.parse_args()
    if paths.output.resolve() in {paths.source.resolve(), paths.atlas.resolve()}:
        parser.error("Output must be separate from the inputs")
    result = patch(paths.source.read_bytes(), paths.atlas.read_bytes())
    paths.output.write_bytes(result)
    print("M07_RENDER_ONLY_REVERSE_DIFF_PASS", hashlib.sha256(result).hexdigest())
