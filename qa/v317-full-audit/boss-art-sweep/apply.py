from pathlib import Path
from hashlib import sha256
import sys
a=Path(sys.argv[1]).read_bytes()
assert sha256(a).hexdigest()=='20e1bcb2b4b2e7e9a191c13aef448f7c58c368c78b5d119831f4029ab2b19fc3'
old=b"if(d.atlas){try{af263BossImg(d.atlas,'attack');af263BossImg(d.atlas,'death');}catch(_){}}"
new=b"if(d.atlas){AF263_BOSS_IMG[d.atlas+'|idle']=im;try{af263BossImg(d.atlas,'attack');af263BossImg(d.atlas,'death');}catch(_){}}"
assert a.count(old)==1
b=a.replace(old,new)
assert b.count(new)==1 and b.replace(new,old)==a
Path(sys.argv[2]).write_bytes(b)
print(sha256(b).hexdigest())
