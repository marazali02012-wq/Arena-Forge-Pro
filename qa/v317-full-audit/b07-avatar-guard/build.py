from pathlib import Path
import hashlib, sys
src,dst=map(Path,sys.argv[1:])
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc'
old=b"const hv=$('homeAvatar');if(hv)hv.src=af332DataUrl(id,h.outfit,'face');"
new=b"const hv=$('homeAvatar');if(hv){const portrait=af332DataUrl(id,h.outfit,'face');if(hv.getAttribute('src')!==portrait)hv.src=portrait;}"
assert raw.count(old)==1
out=raw.replace(old,new,1)
assert out.replace(new,old,1)==raw
dst.write_bytes(out)
print(hashlib.sha256(out).hexdigest())
