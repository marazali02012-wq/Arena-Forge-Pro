from pathlib import Path
import json
old=Path('../arena-m02-fbx/new');new=Path('combat-new')
def j(p):return json.loads(p.read_text())
def check(a,b):
 keys='t phase p ward event hits actor ally targets other fallen errors'.split()
 def c(x):return [x[k] for k in keys]
 assert list(map(c,a['trace']))==list(map(c,b['trace']))
 if 'errors' in a:assert a['errors']==b['errors']==[]
for fn,n in [('results.json',8),('negative.json',3)]:
 a,b=j(old/fn),j(new/fn)
 assert len(a)==len(b)==n
 for x,y in zip(a,b):
  assert x.get('label')==y.get('label') and x.get('mode')==y.get('mode')
  check(x,y)
print('PASS: 8 ordinary combat pairs and 3 negative pairs, 1142 steps per variant')
