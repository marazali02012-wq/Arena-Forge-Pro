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
START = "  try{enemySharedHP=Math.max(1,Math.min(enemySharedHP,af310PortalAmount(portalHp)||enemySharedHP));}catch(e){}\n  return true;\n}\nwindow.AFPGuideHost=".encode()
HUD = "  try{enemySharedHP=Math.max(1,Math.min(enemySharedHP,af310PortalAmount(portalHp)||enemySharedHP));}catch(e){}\n  updateHUD(); // Refresh the initial training portal before the first card.\n  return true;\n}\nwindow.AFPGuideHost=".encode()
if result.count(START) != 1 or HUD in result:
    raise SystemExit("ambiguous training HUD anchor")
result = result.replace(START, HUD, 1)
if result.replace(HUD, START, 1).replace(INSERT, b"", 1) != data:
    raise SystemExit("training HUD patch must be reversible")
dst.write_bytes(result)
print(hashlib.sha256(result).hexdigest())
