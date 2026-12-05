"""Apply the validated damage-safe caption placement to the two further verified cards."""
from pathlib import Path
import sys,hashlib
p,q=map(Path,sys.argv[1:])
raw=p.read_bytes();s=raw.decode()
assert hashlib.sha256(raw).hexdigest()=='4fa4bd5caef9e82fe3727be0cdb30fe7714174dad512c31ec5c44cfb6025018e'
a="  const swordTitle=f.card==='af37_kilicli_asker';"
b="  const swordTitle=f.card==='af37_kilicli_asker'||f.card==='af37_agir_zirhli'||f.card==='af37_kizil_duellocu';"
assert s.count(a)==1
t=s.replace(a,b,1);assert t.replace(b,a,1)==s
q.write_text(t);print(hashlib.sha256(t.encode()).hexdigest())
