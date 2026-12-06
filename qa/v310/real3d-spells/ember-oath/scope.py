from pathlib import Path
import tempfile,sys
here=Path(__file__).resolve().parent
prev,next_path=(Path(p).resolve() for p in sys.argv[1:3])
data=next_path.read_bytes()
script=(here/'patch.py').read_text()
assert ' return s.replace(a,b)' in script
script=script.replace(' return s.replace(a,b)',' journal.append((a,b));return s.replace(a,b)')
journal=[]
with tempfile.TemporaryDirectory() as t:
 out=Path(t)/'repeat.html'
 sys.argv=['patch.py',str(prev),str(out)]
 exec(compile(script,'patch.py','exec'),{'__file__':str(here/'patch.py'),'journal':journal})
 assert out.read_bytes()==data
for a,b in reversed(journal):
 assert data.count(b)==1
 data=data.replace(b,a)
assert data==prev.read_bytes()
print(f'{len(journal)} scoped visual changes reversed; exact prior wind candidate bytes.')
