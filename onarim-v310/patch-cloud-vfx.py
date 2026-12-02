#!/usr/bin/env python3
"""Apply the M06-only painted wind atlas to the exact accepted M04 source."""
import argparse
import base64
import hashlib
from pathlib import Path

BASE = "92e7cf76c86bd4b25c63436d6dfbc7d8d7ee98b2855fb7c34fc0c86717d8607b"
ATLAS = "cd2849093267a338f3f8b1a441aa15896d2eb7b9c499f5b047c2b1c995832edf"
HELPER = r"""/* AF310_CLOUD_VISUAL_ONLY */
const AF310_CLOUD = 'afn_bulut_dalgici';
let af310CloudImage;
function af310CloudFrame(frame,x,y,w,h,alpha,flip){
  if(!af310CloudImage){
    af310CloudImage=new Image();
    af310CloudImage.decoding='async';
    af310CloudImage.src='data:image/webp;base64,__ATLAS__';
  }
  const image=af310CloudImage;
  if(!image.complete||image.naturalWidth!==512||image.naturalHeight!==384)return false;
  ctx.save();
  try{
    ctx.globalAlpha*=alpha;
    ctx.translate(x,y);
    if(flip)ctx.scale(-1,1);
    ctx.drawImage(image,(frame%4)*128,Math.floor(frame/4)*128,128,128,-w/2,-h*114/128,w,h);
  }finally{ctx.restore();}
  return true;
}
function af310CloudCue(u,P){
  if(u.heroType!==AF310_CLOUD||u._afBattleGhost)return;
  const at=af285Pos(u),dir=af285Dir(u);
  if(P.s===AF285_WIND){
    af310CloudFrame(Math.min(1,Math.floor(P.p*2)),at.x-dir*at.px*.23,at.y+2,at.px*1.08,at.px,Math.min(1,P.p*2)*.8,dir<0);
  }else if(P.s===AF285_CAST&&u.team==='ally'&&u._vis&&(u._af285AirUntil||0)>elapsed){
    const p=Math.max(0,Math.min(1,P.p));
    af310CloudFrame(4+Math.min(3,Math.floor(p*4)),at.x-dir*at.px*.32,at.y-at.px*.11,at.px*1.22,at.px*1.08,.82,dir<0);
  }
}
function af310CloudDash(f,p){
  if(f.card!==AF310_CLOUD||!Number.isFinite(f.x1))return false;
  const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1),px=b.px;
  const dir=b.x<a.x?-1:1;
  const span=Math.min(px*2.45,Math.abs(b.x-a.x)+px*.65);
  return af310CloudFrame(4+Math.min(3,Math.floor(p*4)),b.x-dir*span*.28,b.y-px*.35,span,px*1.08,(1-p)*.88,dir<0);
}
function af310CloudBurst(f,p){
  if(f.card!==AF310_CLOUD)return false;
  const at=af285At(f.lane,f.x0),px=at.px;
  const launch=f.b<1;
  const frame=launch?2+Math.min(1,Math.floor(p*2)):8+Math.min(3,Math.floor(p*4));
  return af310CloudFrame(frame,at.x,at.y+px*.05,px*(launch?1.45:1.68),px*(launch?1.35:1.05),Math.min(1,(1-p)*(launch?1.7:1.4)),f.team==='enemy');
}
"""


def edit_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f"Expected one source anchor for {old[:80]!r}")
    return source.replace(old, new, 1)


def patch(source, atlas):
    if hashlib.sha256(source).hexdigest() != BASE:
        raise ValueError("Expected the accepted M04 V4 HTML")
    if hashlib.sha256(atlas).hexdigest() != ATLAS:
        raise ValueError("Unexpected Cloud Dive atlas")
    helper = HELPER.replace("__ATLAS__", base64.b64encode(atlas).decode("ascii"))
    start = "const af310RamCaptionRects=[];"
    poses = "    if(!P||!def.vis)continue;"
    dash = "  if(f.card==='afn_alize_bicakli'&&af310AlizeDash(f,p))return;"
    render = "    ctx.save();try{fn(f,p);}catch(e){}finally{ctx.restore();}"
    edits = [
        (start, helper + start),
        (poses, "    if(P&&u.heroType===AF310_CLOUD)af310CloudCue(u,P);\n" + poses),
        (dash, dash + "\n  if(af310CloudDash(f,p))return;"),
        (render, """    ctx.save();
    try{
      // The original cleanup suppresses the generic ability_burst renderer.
      if(f.k!=='ability_burst'||!af310CloudBurst(f,p))fn(f,p);
    }catch(e){}finally{ctx.restore();}"""),
    ]
    result = source.decode("utf-8")
    for old, new in edits:
        result = edit_once(result, old, new)
    restored = result
    for old, new in reversed(edits):
        restored = edit_once(restored, new, old)
    if restored.encode("utf-8") != source:
        raise ValueError("Reversing the visual edits did not restore the source")
    return result.encode("utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("atlas", type=Path)
    parser.add_argument("output", type=Path)
    paths = parser.parse_args()
    if paths.output.resolve() in {paths.source.resolve(), paths.atlas.resolve()}:
        parser.error("Output must be separate from the inputs")
    candidate = patch(paths.source.read_bytes(), paths.atlas.read_bytes())
    paths.output.write_bytes(candidate)
    print("M06_RENDER_ONLY_REVERSE_DIFF_PASS", hashlib.sha256(candidate).hexdigest())
