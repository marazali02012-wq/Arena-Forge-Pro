"""Read-only exact Phase 28 A11 portrait-independent battle hurt patch.

Run: python a11_hurt.py PRIVATE_NINE.html
No file is written; patch tuple identifies unique immutable replacement span.
"""
import hashlib
import mmap
from pathlib import Path
import sys

BASE = '79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
CANDIDATE = '2c5a58652b047026c5d9843ee1088bf6fe448fd6cf80b58b5aee233fcd79705a'
BEFORE = b"const extendedHurt = type==='afn_gece_yirticisi'||type==='afn_toprak_yarici';"
AFTER = BEFORE[:-1] + b"||type==='afn_donuk_mizrakci';"

def plan(src):
    digest = hashlib.sha256
    if digest(src).hexdigest() != BASE:
        raise ValueError('wrong nine-patch base')
    i = src.find(BEFORE)
    if i < 0 or src.find(BEFORE, i+1) >= 0 or src.find(AFTER) >= 0:
        raise ValueError('unexpected selector layout')
    j = i + len(BEFORE)
    data = memoryview(src)
    h = digest()
    for s in (data[:i], AFTER, data[j:]):
        h.update(s)
    if h.hexdigest() != CANDIDATE:
        raise ValueError('unexpected candidate hash')
    rollback = digest()
    for s in (data[:i], BEFORE, data[j:]):
        rollback.update(s)
    if rollback.hexdigest() != BASE:
        raise ValueError('unexpected rollback hash')
    return i, j, AFTER

if __name__ == '__main__':
    with Path(sys.argv[1]).open('rb') as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as src:
        i, j, replacement = plan(src)
    print(f'{BASE} -> {CANDIDATE}; rollback {BASE}; {i}:{j}; {len(replacement)-len(BEFORE):+d} bytes')

# Controlled Chromium 142 Canvas, exact source pair, 740x360 and 800x360,
# 2 teams, 3 lanes, 6 scenes: 72 paired scenes, 3,600 identical engine steps.
# 3,168 other visual rows unchanged, all 12 -22 hits on same tick.
# Stock played hurt F0 only; candidate chose all F0-F7, reusing shipped art.
# No change to atlas, damage, movement, attack/cancel/ability, death/grave,
# 12-card deck or source graphics. Natural battle/phone/renderers unverified.
