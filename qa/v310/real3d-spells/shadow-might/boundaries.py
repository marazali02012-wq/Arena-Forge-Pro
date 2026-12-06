from pathlib import Path
import json,sys
for f in sys.argv[1:]:
 rows=json.loads(Path(f).read_text())['rows']
 for row in rows:
  key=row['key']; t=row['trace']; mode=key.split('-')[-1]
  if mode not in {'natural','refresh','move','kill'}:continue
  acts=t[-1]['acts'];assert acts
  live=[s for s in t if s['render']]
  last=acts[-1]['now']+8
  if mode in {'natural','refresh'}:
   pre=[s for s in live if (acts[0]['now']+8 if mode=='refresh' else last-.31)<s['now']<last]
   post=[s for s in live if last<=s['now']<last+.44]
   assert pre and post and any(s['mesh'] for s in pre),key
   assert all(not s['mesh'] for s in post),key
   print(f,key,'before_end',round(pre[-1]['now'],2),'after_end',round(post[0]['now'],2), 'end',round(last,2))
  elif mode=='move':
   s=next(s for s in live[1:] if any(m[6][0]==1 and m[6][2]==2 and abs(m[6][3]-.53)<.000001 for m in s['mesh']))
   print(f,key,'moved',round(s['now'],2))
  else:
   assert any(m[6][0]==1 for s in live[:8] for m in s['mesh']),key
   end=next(s for s in live if s['units'][0][4]<=0)
   assert all(m[6][0]!=1 for s in live if s['now']>=end['now'] for m in s['mesh']),key
   print(f,key,'dead',round(end['now'],2))
