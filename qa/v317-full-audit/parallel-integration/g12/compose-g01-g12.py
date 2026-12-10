"""QA-only twin result. Requires exact G12 V2 and independently verified G01 patch."""
from pathlib import Path
from hashlib import sha256
import ast,sys
src,g01,dst=map(Path,sys.argv[1:])
raw=src.read_bytes()
assert sha256(raw).hexdigest()=='3d990338d579ce44688604d3ffacb7d234602b76eb988e58f1fa5007b9822aeb'
expected={'a','z','old','new'}
names={}
for n in ast.parse(g01.read_text()).body:
 if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in expected:
  exec(compile(ast.Module(body=[n],type_ignores=[]),str(g01),'exec'),names)
assert set(names).issuperset(expected)
a,z=names['a'],names['z']
assert raw.count(a)==1
out=raw.replace(a,z,1)
assert out.count(z)==1 and out.replace(z,a,1)==raw
with dst.open('xb') as f:f.write(out)
print(sha256(out).hexdigest())
