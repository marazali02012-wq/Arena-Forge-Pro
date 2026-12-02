#!/usr/bin/env python3
"""Install original Kor Valley artwork for standard arena and campaign battles."""
import argparse
import base64
import hashlib
from pathlib import Path

BASE = "9fd92b4d85e1c1b0785d4dc1fd7b7622bb40147278dc4ea4480ce3112da9d0c0"
ASSET = "b8c1d54c1ba6314b0b60456a078a23cfac44f48e859a27d222ed01d0394d71f6"


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one source anchor for {old[:100]!r}")
    return text.replace(old, new, 1)


def patch(raw, asset):
    if hashlib.sha256(raw).hexdigest() != BASE:
        raise ValueError("Expected the verified M06 and canvas resize chain")
    if hashlib.sha256(asset).hexdigest() != ASSET:
        raise ValueError("Unexpected Kor Valley artwork")

    data = base64.b64encode(asset).decode("ascii")
    art_table = "const AF349_ARENA_SOURCE = Object.freeze({"
    centers = "const AF349_LANE_SOURCE_CENTERS = Object.freeze({"
    draw = "function drawAF342ArenaArt(eventKey){\n  const artKey=AF349_ARENA_SOURCE[eventKey]?eventKey:'aftower0';"
    prewarm = "const rec=af342GetArenaArt(af366ArenaKeyFor(mode));"
    edits = [
        (art_table, art_table + f"\n  af310KorValley: 'data:image/webp;base64,{data}',"),
        (centers, centers + "\n  af310KorValley: [0, .299, .485, .676, 1],"),
        (prewarm, """const key=af366ArenaKeyFor(mode);
  if(key==='aftower0'&&(mode==='arena'||mode==='campaign'))af342GetArenaArt('af310KorValley');
  const rec=af342GetArenaArt(key);"""),
        (draw, """function drawAF342ArenaArt(eventKey){
  const battleVisible=playing||$('hud').classList.contains('battle-ended');
  const useKorValley=battleVisible&&eventKey==='aftower0'&&(gameMode==='arena'||gameMode==='campaign');
  const proposed=useKorValley?af342GetArenaArt('af310KorValley'):null;
  const artKey=proposed?.loaded&&!proposed.failed?'af310KorValley':(AF349_ARENA_SOURCE[eventKey]?eventKey:'aftower0');"""),
    ]
    result = raw.decode("utf-8")
    for old, new in edits:
        result = replace_once(result, old, new)
    restored = result
    for old, new in reversed(edits):
        restored = replace_once(restored, new, old)
    if restored.encode("utf-8") != raw:
        raise ValueError("Reversing the artwork change did not restore the source")
    return result.encode("utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("artwork", type=Path)
    parser.add_argument("output", type=Path)
    paths = parser.parse_args()
    if paths.output.resolve() in {paths.source.resolve(), paths.artwork.resolve()}:
        parser.error("Output must be separate from the inputs")
    result = patch(paths.source.read_bytes(), paths.artwork.read_bytes())
    paths.output.write_bytes(result)
    print("KOR_VALLEY_RENDER_ONLY_REVERSE_DIFF_PASS", hashlib.sha256(result).hexdigest())
