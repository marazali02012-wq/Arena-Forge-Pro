from pathlib import Path
import json,hashlib,sys
s=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest()=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
k=b'"af37_tas_devi":{"m":26,"model":"arms"'
assert s.count(k)==1
i=s.index(k)+len(b'"af37_tas_devi":')
marker=b'"cuts":[0,10,15,26]'
e=s.index(marker,i)
assert e-i<15000
s=s[:e]+s[e:].replace(marker,b'"cuts":[0,10,20,26]',1)
Path(sys.argv[2]).write_bytes(s)
print(hashlib.sha256(s).hexdigest())
