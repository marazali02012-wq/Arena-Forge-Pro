import json,sys
from pathlib import Path
old,new,out=map(Path,sys.argv[1:]);base=json.loads(old.read_text());cand=json.loads(new.read_text())
a={x['label'].replace('-same','-full'):x for x in base}
b={x['label']:x for x in cand if x['label'].endswith('-full')}
assert len(a)==len(b)==8 and a.keys()==b.keys()
summary=[]
for name,i in a.items():
 j=b[name]
 for c,d in zip(i['trace'],j['trace']):
  for k in ('byId','cols','hits','fx','x','p','t','errors'):
   assert c.get(k)==d.get(k),(name,k,c.get(k),d.get(k))
 assert len(i['trace'])==len(j['trace'])
 summary.append({'case':name,'exactMechanicalTicks':len(j['trace']),'drawnFXTicks':sum(bool(t['m24fx']) for t in j['trace']),'titleOverlaps':sum(bool(t['overlap']) for t in j['trace'])})
out.write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(len(summary),'exact cases',sum(x['exactMechanicalTicks'] for x in summary),'ticks')
