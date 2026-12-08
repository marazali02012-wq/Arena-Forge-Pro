"""A reversible, four-rule FTUE-only candidate. No other asset bytes change."""
from hashlib import sha256
from pathlib import Path
import argparse
p=argparse.ArgumentParser()
p.add_argument('src',type=Path);p.add_argument('dst',type=Path)
a=p.parse_args()
raw=a.src.read_bytes()
if sha256(raw).hexdigest()!='12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc':
 raise SystemExit('not the exact V317 source')
pairs=[]
for rule in (b'#afpFtue{position:fixed;',b'#afpFtue .f-slide{position:absolute;',b'#afpFtue .f-shade{position:absolute;',b'#afpFtue .f-gift{position:absolute;'):
 old=rule+b'inset:0;'
 new=rule+b'top:0;right:0;bottom:0;left:0;inset:0;'
 assert raw.count(old)==1,rule
 pairs.append((old,new))
out=raw
for old,new in pairs:out=out.replace(old,new,1)
check=out
for old,new in pairs:
 assert check.count(new)==1
 check=check.replace(new,old,1)
assert check==raw
with a.dst.open('xb') as output:output.write(out)
print(sha256(out).hexdigest())
