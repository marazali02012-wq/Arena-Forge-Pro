"""Offline QA recipe. Never overwrite the source or change release pins."""
import hashlib
import pathlib
import sys

def patch(source):
    digest = hashlib.sha256(source).hexdigest()
    if digest not in {
        "8edc9f610065d675c80cc767d3268c0335927dd0fbc94965a21f341f4242a10c",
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
        (b"function resize(){\n  if(window.__afpKbdHeld", b"""function resize(atDraw=false){
  // Reallocate only inside the next repaint. Resize events also fire while paused.
  if(playing && atDraw!==true){af3711ResizePending=true;return;}
  if(window.__afpKbdHeld"""),
        (b"af3711ResizePending=false;try{resize();", b"af3711ResizePending=false;try{resize(true);"),
        (b"canvas.width=Math.floor(W*DPR);canvas.height=Math.floor(H*DPR);", b"""const bw=Math.floor(W*DPR),bh=Math.floor(H*DPR);
  if(canvas.width!==bw)canvas.width=bw;
  if(canvas.height!==bh)canvas.height=bh;"""),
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
