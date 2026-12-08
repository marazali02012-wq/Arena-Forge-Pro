from pathlib import Path
import hashlib
import sys

src, dst = map(Path, sys.argv[1:])
data = src.read_bytes()
assert hashlib.sha256(data).hexdigest() == "6748de5e1b17395894f5b02b110afbc246711698b1e47d470aff9e03c4e0292c"
old = b"#hud #duelHeader .duelTimerRow{visibility:hidden!important;}"
new = b"""/* Keep the live timer readable in its existing space, without changing battle layout. */
#hud #duelHeader .duelTimerRow{visibility:visible!important;}
#hud #duelHeader #matchTime{background:linear-gradient(#26334ada,#0d1421ee);border-radius:4px;box-shadow:0 0 0 1px #baa5779e,0 1px 4px #0009;color:#fff1cb;text-shadow:0 1px 2px #060910;}
#hud #duelHeader .af310-final-countdown #matchTime{background:linear-gradient(#6c292dea,#381217f5);box-shadow:0 0 0 1px #f691698e,0 1px 4px #0009;color:#fff0d4;}
"""
assert data.count(old) == 1
data = data.replace(old, new)
dst.write_bytes(data)
print(hashlib.sha256(data).hexdigest())
