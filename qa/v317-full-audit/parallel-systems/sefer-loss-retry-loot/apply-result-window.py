"""Byte-reversible AFQV result presentation fix. Keep settlement and reward data untouched."""
from pathlib import Path
from hashlib import sha256
import sys
source,dest=map(Path,sys.argv[1:3])
old=source.read_bytes();check=lambda b:sha256(b).hexdigest()
assert check(old)==sys.argv[3]
a=b"function bindHud(){const hud=$('hud');if(!hud||hud.__afqvObs)return !!hud;live=hud.classList.contains('battle-live');\n hud.__afqvObs=new MutationObserver(()=>{const l=hud.classList.contains('battle-live');if(l&&!live){takeStart();wasPlaying=true;}live=l;});"
b=b"function bindHud(){const hud=$('hud');if(!hud||hud.__afqvObs)return !!hud;const active=()=>hud.classList.contains('battle-live')&&!hud.classList.contains('battle-ended');live=active();\n hud.__afqvObs=new MutationObserver(()=>{const l=active();if(l&&!live){takeStart();wasPlaying=true;}live=l;});"
assert old.count(a)==1 and old.count(b)==0
new=old.replace(a,b)
assert new.count(b)==1 and new.replace(b,a)==old
assert not dest.exists() or dest.read_bytes()==new
dest.write_bytes(new);print(check(new))
