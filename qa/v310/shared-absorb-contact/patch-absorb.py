from pathlib import Path
import hashlib, sys
prior='176c60de66613b49e11ae57a59a0770422fbf00fce2591a695ec5f2b3b455c87'
source, target=map(Path,sys.argv[1:])
raw=source.read_bytes()
assert source.resolve()!=target.resolve() and hashlib.sha256(raw).hexdigest()==prior
anchor=b'function af327DrawFx(){\n const s=af327S;'
line=b'  if((u._af263CueUntil||0)>now){\n    const k=u._af263CueKind,'
replacement=b'  if((u._af263CueUntil||0)>now&&!afSharedAbsorbContact(u,v,now)){\n    const k=u._af263CueKind,'
new=Path(__file__).with_name('absorb-contact.js').read_bytes()
assert raw.count(anchor)==raw.count(line)==1
out=raw.replace(anchor,new+anchor).replace(line,replacement)
assert out.replace(new+anchor,anchor).replace(replacement,line)==raw
target.write_bytes(out)
print(hashlib.sha256(out).hexdigest())
