from pathlib import Path
from hashlib import sha256
import sys
source,target=map(Path,sys.argv[1:]); base=source.read_bytes()
assert source.resolve()!=target.resolve()
assert sha256(base).hexdigest()=='5db329fc67647afed0ea24861a33a3657a0752a8215dc83aeb87b487dceb5b79'
anchor=b'function af327DrawFx(){\n const s=af327S;'
old=next(line for line in base.splitlines(keepends=True) if line.startswith(b'  if((u.stunUntil||0)>now)') and b'#fff3a6' in line)
after=b'  afV310StunSpark(u,v,now);\n'
js=Path(__file__).with_name('stun-spark.js').read_bytes()
assert base.count(anchor)==base.count(old)==1
out=base.replace(anchor,js+anchor).replace(old,after)
assert out.replace(js+anchor,anchor).replace(after,old)==base
target.write_bytes(out)
print(sha256(out).hexdigest())
