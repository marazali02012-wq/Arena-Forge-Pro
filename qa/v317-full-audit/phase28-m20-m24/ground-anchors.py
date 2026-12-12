"""Isolated combined M20/M24 visual fix; verified against both isolated candidates."""
from pathlib import Path
import hashlib
import sys

stock = "79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73"
candidate = "6c522e08b04c939e244c00723d99dbad5e4ad4b811bb7f6f945fc2f9a197775a"
src, dst = map(Path, sys.argv[1:])
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == stock
before = b"const pos=f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'?c:(t?af285Pos(t):c);"
after = b"""const ground=(f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram')||(f.card==='af37_alev_muhafizi'&&name==='fx_fire_shield')||(f.card==='afn_kutup_kiricisi'&&name==='fx_302_ice');
  const pos=ground?c:(t?af285Pos(t):c);"""
assert raw.count(before) == 1
result = raw.replace(before, after, 1)
assert result.count(after) == 1 and result.replace(after, before, 1) == raw
assert hashlib.sha256(result).hexdigest() == candidate
with dst.open("xb") as file:
    file.write(result)
print(candidate)
