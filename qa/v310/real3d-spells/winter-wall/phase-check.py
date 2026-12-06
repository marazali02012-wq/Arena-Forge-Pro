import json,sys
from pathlib import Path
for file in sys.argv[1:]:
 data=json.loads(Path(file).read_text())
 cases=0
 for r in data['rows']:
  a=r['trace']
  if r['key'].startswith('enemy-2-7-800-preview'):
   ws=[w for w in a[-1]['walls'] if w[1]=='enemy']
   assert len(ws)==2 and ws[0][4]==0 and ws[0][8] and ws[1][4]>0 and ws[1][9] and not ws[1][8],ws
   cases+=1
   print(r['key'],[(w[3],w[4],w[8]) for w in ws])
  if r['key'].endswith('-double'):
   if r['key'].startswith('ally-1-7'):
    m=[w for w in a[22]['walls'] if w[1]=='ally']
    assert len(m)==2 and m[0][8] and m[0][4]==0 and m[1][4]>0 and m[1][9] and not m[1][8],m
    cases+=1
    print(r['key'],[(w[3],w[4],w[8]) for w in m])
 assert cases==2,(file,cases)
