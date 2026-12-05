from pathlib import Path
import re,hashlib,sys
a,b=(Path(p).read_bytes() for p in sys.argv[1:3])
assert hashlib.sha256(a).hexdigest()=='2c5a22dcef7bbb9966647a17141b8755a826a81a92c06a25b62cac9b7eeb513b'
before=re.search(rb'^  const labelX=.*$',a,re.M).group()
assert b.count(b'function afM17CaptionX(')==1
s,n=re.subn(rb'function afM17CaptionX\(pos,half,team\)\{.*?^\}\n(?=AF285_VFX.label)',b'',b,count=1,flags=re.M|re.S)
assert n==1
s,n=re.subn(rb'^  const labelX=.*$',lambda _:before,s,count=1,flags=re.M)
assert n==1 and s==a
print('M17_V3_TITLE_ONLY_EXACT')
