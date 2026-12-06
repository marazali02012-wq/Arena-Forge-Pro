from pathlib import Path
import tempfile,sys
root=Path(__file__).resolve().parent
old,new=(Path(p).resolve() for p in sys.argv[1:3]);data=new.read_bytes()
src=(root/'patch.py').read_text();assert ' return s.replace(a,b)' in src
src=src.replace(' return s.replace(a,b)',' pairs.append((a,b));return s.replace(a,b)')
pairs=[]
with tempfile.TemporaryDirectory() as t:
 out=Path(t)/'repeat'
 sys.argv=['patch.py',str(old),str(out)]
 exec(compile(src,'patch.py','exec'),{'__file__':str(root/'patch.py'),'pairs':pairs})
 assert out.read_bytes()==data
for a,b in reversed(pairs):
 assert data.count(b)==1
 data=data.replace(b,a)
assert data==old.read_bytes()
print(f'{len(pairs)} visual changes reversed to exact previous bytes.')
