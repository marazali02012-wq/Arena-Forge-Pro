"""Keep battle mode caption readable without moving the HUD."""
import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
d=src.read_bytes()
assert hashlib.sha256(d).hexdigest()=='45f824e0e40fb1a5378c7d5354802aa5c9f39be9090f4c563897a825df8a984f'
old=b'#battleProStrip.notice-active>.battleProPill:not(#battleProEvent){display:none}'
css=b'#hud.battle-live #battleProStrip>#battleProMode{background-color:rgba(12,16,27,.84);border-radius:5px;}\n'
assert d.count(old)==1
d=d.replace(old,css+old)
dst.write_bytes(d);print(hashlib.sha256(d).hexdigest())
