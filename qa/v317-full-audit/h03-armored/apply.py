import hashlib,sys
from pathlib import Path
i,o=map(Path,sys.argv[1:]);s=i.read_bytes()
assert hashlib.sha256(s).hexdigest()=='c1aae0729fa94604f22232ed16610e39cc8f4fcad929f8dce213a081f6ed2ded'
old=b"  if(K.name==='af37_tas_devi'){\n    if(env.dead||env.stun){st.afpStoneSettle=null;"
new=old.replace(b"K.name==='af37_tas_devi'",b"K.name==='af37_tas_devi'||K.name==='af37_agir_zirhli'",1)
assert s.count(old)==1
x=s.replace(old,new,1)
assert x.replace(new,old,1)==s
o.write_bytes(x)
print(hashlib.sha256(x).hexdigest())
