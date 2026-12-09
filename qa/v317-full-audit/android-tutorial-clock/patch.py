#!/usr/bin/env python3
import hashlib
import sys
from pathlib import Path

BASE = "50d19f03fdf0bf6c7871ffc0eb9d38e2ae8f64da45fbf871a65d7e9d76a1478d"
NEEDLE = "const dt=AFPReplay.tickDt(Math.min(.1,rawDt))*Math.max(1,Math.min(2,gameSpeed));elapsed+=dt;".encode()
INSERT = "// First tutorial: the countdown starts only after a card has been successfully placed.\n  if(af35Training&&window.__afpFtueBattle&&matchStats.deployed===0){draw(0);return;}\n  ".encode()
src, dst = map(Path, sys.argv[1:])
data = src.read_bytes()
if hashlib.sha256(data).hexdigest() != BASE:
    raise SystemExit("wrong tutorial-clock base")
if data.count(NEEDLE) != 1 or INSERT in data:
    raise SystemExit("ambiguous tutorial-clock anchor")
result = data.replace(NEEDLE, INSERT + NEEDLE, 1)
if result.replace(INSERT, b"", 1) != data:
    raise SystemExit("tutorial-clock patch must be reversible")
dst.write_bytes(result)
print(hashlib.sha256(result).hexdigest())
