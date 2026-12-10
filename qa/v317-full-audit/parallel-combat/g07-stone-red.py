from hashlib import sha256
from pathlib import Path
import sys
i,o=map(Path,sys.argv[1:3]);raw=i.read_bytes()
assert sha256(raw).hexdigest()=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
pat=b"if(K.name==='af37_tas_devi'||K.name==='af37_agir_zirhli'){\n    if(env.dead||env.stun){st.afpStoneSettle=null;"
assert raw.count(pat)==1
out=raw.replace(pat,pat.replace(b"K.name==='af37_tas_devi'||",b""),1)
with o.open('xb') as f:f.write(out)