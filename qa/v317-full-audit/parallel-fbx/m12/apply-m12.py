"""Bind archived M12 second thrust only to its real, positive damage event."""
from hashlib import sha256
from pathlib import Path
import json,sys
src,out=map(Path,sys.argv[1:3])
stock=src.read_bytes()
assert sha256(stock).hexdigest()=='aba8dd7c23786ec453d6f9b9aaa46504dd9240e42cd78d2cb9c7ee2c8f6c3a37'
raw=Path(__file__).with_name('archived-keys.json').read_bytes()
keys=json.loads(raw)['second']
assert len(keys)==9 and [k[0] for k in keys]==[0,.33,.68,1,1.22,1.46,1.71,1.89,2]
assert all(len(k)==10 for k in keys)
pose=b'function afBulkPose(u,P,now){'
guard=b'   const s=P.s-1,p=clamp(P.p,0,1);'
mark=b'const afV317M08Contact=new WeakSet();'
hit=b"      af285Dmg(u,second,u.atk*.65,true,'#ffe9c7');\n      af285Knock(u,second,.03);"
pairs=(
 (pose,b'const afBulkM12Second='+json.dumps(keys,separators=(',',':')).encode()+b';\n'+pose),
 (guard,guard+b"\n   if(d.m===12&&s===2){\n     const age=window.__AFPM12SecondAge?.(u,now);\n     if(Number.isFinite(age)&&age>=0)return afBulkMix(afBulkM12Second,1+age/.14);\n   }"),
 (mark,b'const afV317M12Second=new WeakMap();\nwindow.__AFPM12SecondAge=(u,now)=>now-(afV317M12Second.get(u?._af285C)??NaN);\n'+mark),
 (hit,b"      const dealt=af285Dmg(u,second,u.atk*.65,true,'#ffe9c7');\n      if(dealt>0)afV317M12Second.set(c,elapsed);\n      af285Knock(u,second,.03);"),
)
data=stock
for a,b in pairs:
 assert data.count(a)==1,a
 data=data.replace(a,b,1)
rollback=data
for a,b in reversed(pairs):
 assert rollback.count(b)==1,b
 rollback=rollback.replace(b,a,1)
assert rollback==stock
with out.open('xb') as f:f.write(data)
print(sha256(data).hexdigest())

