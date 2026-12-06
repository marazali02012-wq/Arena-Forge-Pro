from pathlib import Path
from hashlib import sha256
import sys
source,target=map(Path,sys.argv[1:])
base=source.read_bytes()
assert source.resolve()!=target.resolve()
assert sha256(base).hexdigest()=='a812ecb3f868c36e9f45485808d05625cf23a7c8e49c50a4545a938caf1b7ce1'
anchor=b"function af327DrawFx(){\n const s=af327S;"
draw=b" // birim durum i\xc5\x9faretleri\n for(const u of units)"
damage=b"for(const u of att)af327DealDamage(u,each,{team:side.team,color:'#ffe9a6',key:'kahraman:'+side.hero,cmdSide:side});"
new=Path(__file__).with_name('reflect-cue.js').read_bytes()
repls=[(anchor,new+anchor),(draw,b" afDrawDivineEchoes(now);\n"+draw),(damage,b"for(const u of att){const dealt=af327DealDamage(u,each,{team:side.team,color:'#ffe9a6',key:'kahraman:'+side.hero,cmdSide:side});if(dealt>0)afDivineEcho(u,side,+l);}")]
out=base
for a,b in repls:
 assert out.count(a)==1
 out=out.replace(a,b)
rev=out
for a,b in reversed(repls):
 assert rev.count(b)==1
 rev=rev.replace(b,a)
assert rev==base
target.write_bytes(out)
print(sha256(out).hexdigest())
