"""Enable the original M08 FBX recovery frames after a real positive contact."""
from pathlib import Path
from hashlib import sha256
import sys
base,out=map(Path,sys.argv[1:])
stock=base.read_bytes()
assert sha256(stock).hexdigest()=='71e7ef104759e3c749576f60c3b3c0d0675f4dffa090b456370d126bb97f6b3b'
meta=b'"af37_golge_suikastci":{"m":8,"file":"m08-fbx-shadow/shadow-fbx.webp","sha256":"d6dbc9ff05d546096ce1e2786e7ac2a130cc61570b54e3731bbc973b7d564932","cell":128,"normal":[8,12],"phases":[[20,7],[27,4],null],"anchor":121'
guard=b'   if(d.m===8&&u._af285AirUntil>now)return null;'
hit=b"    af285Dmg(u,t,u.atk*(soft?1.5:1.2),true,'#e6c8ff');\n    af285Emit('shadow_dash'"
mark=b'const af310RamLabelOwners=new WeakMap();'
pairs=(
 (meta,meta.replace(b'[[20,7],[27,4],null]',b'[[20,7],[27,4],[31,9]]')),
 (guard,b'   if(d.m===8&&(u._af285AirUntil>now||(phase===3&&!window.__AFPM08Contact?.(u))))return null;'),
 (hit,b"    const dealt=af285Dmg(u,t,u.atk*(soft?1.5:1.2),true,'#e6c8ff');\n    if(dealt>0)afV317M08Contact.add(c);\n    af285Emit('shadow_dash'"),
 (mark,b'const afV317M08Contact=new WeakSet();\nwindow.__AFPM08Contact=u=>afV317M08Contact.has(u?._af285C);\n'+mark),
)
data=stock
for a,b in pairs:
 assert data.count(a)==1,a
 data=data.replace(a,b,1)
undo=data
for a,b in reversed(pairs):
 assert undo.count(b)==1,b
 undo=undo.replace(b,a,1)
assert undo==stock
with out.open('xb') as f:f.write(data)
print(sha256(data).hexdigest())

