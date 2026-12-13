"""Two compatible Astra edits for exact combined 326. Existing resize/repaint path retained. QA only."""
import hashlib
import pathlib
import sys

def patch(source):
    digest = hashlib.sha256(source).hexdigest()
    if digest not in {
        "3becfe9727cbc867e8c67546eb564c0b0d2f35acc4080386b24c6fbb439f35e6",
    }:
        raise ValueError("Unexpected client")
    edits = [
        (b"if(glCanvas.width!==cw||glCanvas.height!==bh){glCanvas.width=cw;glCanvas.height=bh;}",
         b"if(glCanvas.width!==cw){glCanvas.width=cw;}if(glCanvas.height!==bh){glCanvas.height=bh;}"),
        (b"const moving = !u._afBattleGhost && u.lane === st.lane && distance > .00001 && distance < .13;",
         b"""const advanced = distance > .00001 && distance < .13;
   // Repainting a paused tick must keep the planted foot without advancing the stride.
   const moving = !u._afBattleGhost && u.lane === st.lane &&
     (advanced || (distance === 0 && now === st.walkAt));
   st.walkAt = moving ? now : null;"""),
    ]
    html = source
    for old, new in edits:
        if html.count(old) != 1 or new in html:
            raise ValueError(old)
        html = html.replace(old, new)
    restored = html
    for old, new in reversed(edits):
        restored = restored.replace(new, old)
    if restored != source:
        raise ValueError("Reverse mismatch")
    return html

if __name__ == "__main__":
    result = patch(pathlib.Path(sys.argv[1]).read_bytes())
    with open(sys.argv[2], "xb") as out:
        out.write(result)
