"""Apply the validated damage-safe caption placement to the two further verified cards."""
from pathlib import Path
import sys,hashlib
p,q=map(Path,sys.argv[1:])
raw=p.read_bytes();s=raw.decode()
assert hashlib.sha256(raw).hexdigest()=='c81c64660b41035b162b99680de7275ae4619ee7a5466aca6fef624475df4464'
a="  const swordTitle=f.card==='af37_kilicli_asker';"
b="  const swordTitle=f.card==='af37_kilicli_asker'||f.card==='af37_agir_zirhli'||f.card==='af37_kizil_duellocu';"
assert s.count(a)==1
t=s.replace(a,b,1);assert t.replace(b,a,1)==s
q.write_text(t);print(hashlib.sha256(t.encode()).hexdigest())
