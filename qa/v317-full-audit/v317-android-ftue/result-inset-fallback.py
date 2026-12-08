"""Two-stage reversible legacy WebView overlays: FTUE plus result only."""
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
# The base modal uses inset-only. Target only the result modal, not every dialog.
marker=b'<style id="AFQA_VICTORY_V36067_CSS">\n'
assert raw.count(marker)==1
pairs.append((marker,marker+b'#end.modal{top:0;right:0;bottom:0;left:0}\n'))
for rule,offset in (
 (b'#end .afqv{position:absolute;', b'0'),
 (b'.afqv-bg{position:absolute;', b'-4%'),
 (b'.afqv-bg::after{content:"";position:absolute;', b'0'),
 (b'.afqv-chip::before{content:"";position:absolute;', b'0'),
 (b'.afqv-head::before{content:"";position:absolute;', b'0'),
 (b'.afqv-tile::after{content:"";position:absolute;', b'-4px'),
 (b'#end .afqv .afqv-btn::before{content:"";position:absolute;', b'0'),
):
 old=rule+b'inset:'+offset+b';'
 new=rule+b''.join(edge+b':'+offset+b';' for edge in (b'top',b'right',b'bottom',b'left'))+b'inset:'+offset+b';'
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
