#!/usr/bin/env python3
"""Keep the live battlefield painted across canvas resize events."""
import hashlib
import sys
from pathlib import Path

BASE = "6c0d171aee3394e602873a57c3dd498721f2a8db458404eb94a39bceac7ff910"

source, output = map(Path, sys.argv[1:])
if source.resolve() == output.resolve():
    raise ValueError("Output must be separate from the source")
original = source.read_bytes()
if hashlib.sha256(original).hexdigest() != BASE:
    raise ValueError("Expected the verified M06 V2 candidate")
edits = [
    ("function resize(){", "function resize(fromDraw=false){"),
    (
        "  canvas.width=Math.floor(W*DPR);canvas.height=Math.floor(H*DPR);",
        """  const width=Math.floor(W*DPR),height=Math.floor(H*DPR);
  const needsPaint=width!==canvas.width||height!==canvas.height;
  if(width!==canvas.width)canvas.width=width;
  if(height!==canvas.height)canvas.height=height;""",
    ),
    (
        "  updateLaneMetrics();\n  if(!playing)drawBackground();",
        """  updateLaneMetrics();
  if(!playing)drawBackground();
  else if(needsPaint&&fromDraw!==true&&window.__AFPBattleSceneFrameReady)draw(0);""",
    ),
    (
        "if(af3711ResizePending){af3711ResizePending=false;try{resize();}catch(_){}}drawBackground();",
        "if(af3711ResizePending){af3711ResizePending=false;try{resize(true);}catch(_){}}drawBackground();",
    ),
]
candidate = original.decode("utf-8")
for old, new in edits:
    if candidate.count(old) != 1:
        raise ValueError(f"Expected one source anchor for {old[:80]!r}")
    candidate = candidate.replace(old, new, 1)
restored = candidate
for old, new in reversed(edits):
    if restored.count(new) != 1:
        raise ValueError(f"Expected one reverse anchor for {new[:80]!r}")
    restored = restored.replace(new, old, 1)
if restored.encode("utf-8") != original:
    raise ValueError("Reversing the rendering change did not restore the source")
output.write_bytes(candidate.encode("utf-8"))
print("BATTLE_RESIZE_RENDER_ONLY_REVERSE_DIFF_PASS", hashlib.sha256(output.read_bytes()).hexdigest())
