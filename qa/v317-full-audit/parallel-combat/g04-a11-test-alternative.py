from pathlib import Path
import sys,hashlib
a=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(a).hexdigest()=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
q=b"frame = Math.min(gentleHurt ? 0 : 7, Math.floor(Math.max(0, now - st.hurtAt) * 25));"
assert a.count(q)==1
z=a.replace(q,b"frame = type==='afn_donuk_mizrakci'&&gentleHurt ? 1 : Math.min(gentleHurt ? 0 : 7, Math.floor(Math.max(0, now - st.hurtAt) * 25));")
Path(sys.argv[2]).write_bytes(z)
print(hashlib.sha256(z).hexdigest())
