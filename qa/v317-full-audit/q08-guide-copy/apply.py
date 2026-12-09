"""Make the first chest hint true regardless of which mode or result the player saw."""
import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:3]); d=src.read_bytes()
assert hashlib.sha256(d).hexdigest()=='db3b4826f1ea66847477193b6438aee09e2e119d9923faa8cfca38e5d632d5ce'
old="Portalı yıktın, ilk zaferin! İlk sandığın hazır: SANDIKLAR\\'a gir ve aç.".encode()
new="Bir sandığın hazır. SANDIKLAR’a gir ve sandığını aç.".encode()
assert d.count(old)==1
d=d.replace(old,new)
dst.write_bytes(d);print(hashlib.sha256(d).hexdigest())
