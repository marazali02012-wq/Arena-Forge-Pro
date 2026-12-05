import re,sys,subprocess
from pathlib import Path
rx=re.compile(r'<script\b([^>]*)>([\s\S]*?)</script\s*>',re.I)
old,new=[Path(p).read_text() for p in sys.argv[1:3]]
s,t=rx.findall(old),rx.findall(new)
assert len(s)==len(t)
changed=[]
for i,((a,x),(b,y)) in enumerate(zip(s,t)):
 if x!=y:
  assert a==b and 'src=' not in a
  tmp=Path(f'changed{i}.js');tmp.write_text(y);subprocess.run(['node','--check',tmp],check=True);tmp.unlink();changed.append(i)
rx=re.compile(r'data:(?:image|font|audio)/[^,]+,[A-Za-z0-9+/=]+')
assert rx.findall(old)==rx.findall(new)
print('Syntax',changed,'assets',len(rx.findall(new)),'added bytes',len(new.encode())-len(old.encode()))
