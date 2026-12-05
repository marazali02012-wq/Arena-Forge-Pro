import json,hashlib
from pathlib import Path
def read(d,n='results.json'):return json.loads(Path(d,n).read_text())
out={}
for card,num in [('m02',8),('m10',16)]:
 a,b=read(card+'-caption'),read(card+'-caption-fix')
 assert len(a)==len(b)==num,(card,len(a),len(b))
 stats=[]
 for x,y in zip(a,b):
  ta=x['trace'];tb=y['trace'];assert len(ta)==len(tb)
  X=sum(bool(f['titleClash']) for f in ta);Y=sum(bool(f['titleClash']) for f in tb)
  assert not Y,(card,y['label'],X,Y)
  def clean(t):
   z=t.copy();z.pop('titleClash');z.pop('overlap',None)
   return z
  assert [clean(t) for t in ta]==[clean(t) for t in tb],(card,y['label'])
  if card=='m10':assert not any(t['overlap'] for t in tb if '-0-' in y['label'])
  stats.append(dict(label=y['label'],rows=len(tb),title_overlap={'before':X,'after':Y}))
 out[card]={'scenes':stats,'frames':sum(s['rows'] for s in stats),'before_total':sum(s['title_overlap']['before'] for s in stats),'after_total':sum(s['title_overlap']['after'] for s in stats)}
 assert out[card]['before_total']>0
a,b=[read(x,'negative.json') for x in ['m02-caption','m02-caption-fix']]
assert len(a)==len(b)==3
for x,y in zip(a,b):
 u=[{k:v for k,v in t.items() if k!='titleClash'} for t in x['trace']]
 v=[{k:v for k,v in t.items() if k!='titleClash'} for t in y['trace']]
 assert u==v and not any(t['titleClash'] for t in y['trace'])
out['m02_negative_steps']=sum(len(x['trace']) for x in a)
out['sha256']={n:hashlib.sha256(Path(n).read_bytes()).hexdigest() for n in ['m01-fix.html','m02-m10-fix.html']}
Path(__file__).with_name('verified.json').write_text(json.dumps(out,indent=2)+'\n')
print({c:(out[c]['before_total'],out[c]['after_total'],out[c]['frames']) for c in ('m02','m10')})
