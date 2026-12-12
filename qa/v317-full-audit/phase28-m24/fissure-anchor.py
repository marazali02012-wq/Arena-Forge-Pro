"""M24 isolated visual fix — 72 desktop Canvas pairs, no live acceptance."""
from pathlib import Path
import hashlib
import sys

stock = "79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73"
candidate = "cb361b9399740c7006af01be0c76fd2b929707074d0eaef5d22e6124cde3d595"
source, out = map(Path, sys.argv[1:])
raw = source.read_bytes()
assert hashlib.sha256(raw).hexdigest() == stock
before = b"const pos=f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'?c:(t?af285Pos(t):c);"
after = b"const pos=(f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'||f.card==='afn_kutup_kiricisi'&&name==='fx_302_ice')?c:(t?af285Pos(t):c);"
assert raw.count(before) == 1
result = raw.replace(before, after, 1)
assert result.count(after) == 1 and result.replace(after, before, 1) == raw
assert hashlib.sha256(result).hexdigest() == candidate
with out.open("xb") as file:
    file.write(result)
print(candidate)
