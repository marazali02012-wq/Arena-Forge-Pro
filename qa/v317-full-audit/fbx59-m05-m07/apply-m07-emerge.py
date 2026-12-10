"""Use only existing V310 M07 FBX atlas recovery cells in exact V317 QA."""
from pathlib import Path
from hashlib import sha256
import sys
base,out=map(Path,sys.argv[1:])
stock=base.read_bytes()
assert sha256(stock).hexdigest()=='7dab89d32344c5fd25ce786825126e145da5fbbd4ad4f1dab20b0f1a79ac161a'
data=stock
meta=b'"afn_toprak_yarici":{"m":7,"file":"m07-fbx-earth/earth-fbx.webp","sha256":"1e09fad0195941adea3e7b13408795c4f32725452b06d7eaf9655e0344aa11bc","cell":80,"normal":[9,15],"phases":[[24,6],null,null],"anchor":0'
guard=b'   if(d.m===7&&u._af285TunnelUntil>now)return null;'
arrive=b"    af285AreaHit(u,u.x,.094,.97,true,3,5);\n    af285LibEmit(u,'fx_302_earth'"
defn=b'const af310RamLabelOwners=new WeakMap();'
pairs=(
 (meta,meta.replace(b'[[24,6],null,null]',b'[[24,6],null,[30,10]]')),
 (guard,b"   if(d.m===7&&(u._af285TunnelUntil>now||(phase===3&&!window.__AFPM07Emerged?.(u))))return null;"),
 (arrive,b"    afV317M07Emerged.add(c);\n"+arrive),
 (defn,b'const afV317M07Emerged=new WeakSet(); /* visual-only: completed casts, no persistent unit state */\nwindow.__AFPM07Emerged=u=>afV317M07Emerged.has(u?._af285C);\n'+defn),
)
for a,b in pairs:
 assert data.count(a)==1
 data=data.replace(a,b,1)
undo=data
for a,b in reversed(pairs):
 assert undo.count(b)==1
 undo=undo.replace(b,a,1)
assert undo==stock
with out.open('xb') as f:f.write(data)
print(sha256(data).hexdigest())
