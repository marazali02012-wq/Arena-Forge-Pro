"""Isolated replay scope fix, reversible and SHA verified. Does not touch canonical."""
from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3])
old=src.read_bytes()
digest=lambda data:hashlib.sha256(data).hexdigest()
assert digest(old)==sys.argv[3]
pairs=[
 (b"||!af36IsCustom(af36Run.lastMode)||playing)return;",b"||!(af36IsCustom(gameMode)&&af36Run.lastMode===gameMode)||playing)return;"),
 (b"if(af36IsCustom(af36Run.lastMode))return true;const k=",b"if(af36IsCustom(gameMode)&&af36Run.lastMode===gameMode)return true;const k="),
 (b"if(af36IsCustom(af36Run.lastMode)){end.classList.add('hide');af36Start(af36Run.lastMode);return true;}",b"if(af36IsCustom(gameMode)&&af36Run.lastMode===gameMode){end.classList.add('hide');af36Start(gameMode);return true;}")
]
data=old
for a,b in pairs:
 assert data.count(a)==1 and data.count(b)==0
 data=data.replace(a,b)
reverse=data
for a,b in reversed(pairs):
 assert reverse.count(b)==1
 reverse=reverse.replace(b,a)
assert reverse==old
assert not dst.exists() or dst.read_bytes()==data
dst.write_bytes(data)
print(digest(data))
