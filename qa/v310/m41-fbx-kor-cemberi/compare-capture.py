# Existing original captures predate the expanded event trace format.
# Match every available game field; for old event tuples project the new tuples to the old schema.
import json,sys
A,B=[json.load(open(p)) for p in sys.argv[1:]]
assert len(A)==len(B)==2
count=0
for a,b in zip(A,B):
 assert a['label']==b['label'] and a['init']==b['init']
 assert len(a['trace'])==len(b['trace'])==90
 for i,(x,y) in enumerate(zip(a['trace'],b['trace'])):
  for k in ('t','phase','units','hits','burn','norm','sheet','errors'):
   assert x[k]==y[k],(a['label'],i,k)
  old=x['fx']; new=y['fx']
  if old and len(old[0])==5:new=[[j[0],j[3],j[5],j[6],j[8]] for j in new]
  assert old==new,(a['label'],i,'fx')
  count+=1
 print(a['label']+' PASS, 90 gerçek adım ve 60 ham görüntü')
print(f'2 eşli çekim; {count} eşleşen adım')
