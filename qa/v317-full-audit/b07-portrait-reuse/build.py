#!/usr/bin/env python3
"""Keep current art and avoid setting the same portrait URL."""
import hashlib,sys
from pathlib import Path
inp,out=map(Path,sys.argv[1:3]);before=inp.read_bytes()
assert hashlib.sha256(before).hexdigest()=='f40a88522aaf61d7d2bf76bfecb7f52e3b3c297ac94b69c9ce43ec0cc76556a6'
a=b"      portrait.src=visualPortrait;portrait.loading='lazy';"
b=b"      if(portrait.getAttribute('src')!==visualPortrait)portrait.src=visualPortrait;portrait.loading='lazy';"
assert before.count(a)==1
after=before.replace(a,b,1)
assert after.count(b)==1 and after.replace(b,a,1)==before
with out.open('xb') as f:f.write(after)
print(hashlib.sha256(after).hexdigest())
