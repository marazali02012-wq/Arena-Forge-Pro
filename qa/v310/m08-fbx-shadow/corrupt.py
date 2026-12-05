import re,sys
from pathlib import Path
p,q=map(Path,sys.argv[1:]);s=p.read_text()
a,n=re.subn(r"(const m08Src='data:image/webp;base64,)[^']+",r"\g<1>AAAA",s)
assert n==1
q.write_text(a)
