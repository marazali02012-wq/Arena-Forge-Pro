"""M11 isolated Phase 28 counter target fix. See accompanying QA notes."""
from pathlib import Path
import hashlib
import sys

stock = "79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73"
candidate = "3edde102865496dbba48c1020dde1a7c77314cc50cff4a44b003fc0330aa7402"
src, output = map(Path, sys.argv[1:])
data = src.read_bytes()
assert hashlib.sha256(data).hexdigest() == stock
start = data.index(b"AF285_DEFS.af37_dovus_ustasi={")
end = data.index(b"\n};", start) + 3
old = b"af285Front(u,unitAttackRange(u)+.03)[0];if(!t)return;"
new = b"af285Front(u,unitAttackRange(u)+.03).find(v=>!af323IsShooter(v));if(!t)return;"
assert data[start:end].count(old) == 1
result = data[:start] + data[start:end].replace(old, new, 1) + data[end:]
assert hashlib.sha256(result).hexdigest() == candidate
with output.open("xb") as file:
    file.write(result)
print(candidate)
