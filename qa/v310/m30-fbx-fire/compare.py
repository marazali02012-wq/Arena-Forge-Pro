from pathlib import Path
import json,math,sys
p,q=map(Path,sys.argv[1:3]);A=json.loads(p.read_text());B=json.loads(q.read_text())
assert [x['label'] for x in A]==[x['label'] for x in B]
rows=0;route={};metrics={}
for a,b in zip(A,B):
 label=a['label'];typ=label.split('-')[-1]
 assert a['init']==b['init']
 for x,y in zip(a['trace'],b['trace'],strict=True):
  for k in ('t','phase','units','hits','burn','norm','errors'): assert x[k]==y[k],(label,k,x[k],y[k])
  assert x['fx']==y['fx'],(label,x['fx'],y['fx'])
  assert not x['draws'] and not x['poses']
  for z in y['draws']:
   lane,x0,x1,lead,alpha,faces=z
   assert lane==int(label.split('-')[1]) and math.isclose(abs(x1-x0),.115)
   assert 0<=lead<=1 and 0<=alpha<=1 and faces in (0,10)
   assert ((x0<x1)==('-ally-' in label))
  rows+=1
 tail=b['trace'][-1]
 draw=sum(len(y['draws']) for y in b['trace']);pose=sum(len(y['poses']) for y in b['trace'])
 route[label]={'phaseFx':draw,'poses':pose,'hits':tail['hits'],'burn':tail['burn'],'normal':tail['norm'],'last':tail['units']}
 if typ in ('full','lite'):
  assert [h[0] for h in tail['hits']]==[6,2,5] and all(h[1]==14 and h[2]-h[3]==14 for h in tail['hits'])
  assert all(math.isclose(h[1],2.8) and h[2]==2 and h[3]==['burn'] for h in tail['burn'])
  assert all(u[2]==1500 for u in tail['units'] if u[0] in (3,4,7))
 if typ in ('normal','lite','death','absent','stun'):assert draw==0,label
 if typ in ('full','ward','immune','move','barrier'):assert draw>0 and pose>0,label
 if typ in ('full','ward','immune','barrier'):
  assert sum(bool(y['fk']) for y in b['trace'])>=22
  first=next(y['t'] for y in b['trace'] if y['hits'])
  cast=next(y['t'] for y in b['trace'] if y['fx'])
  assert math.isclose(first-cast,.2) and next(y['t'] for y in b['trace'] if y['draws'])<=first
 if typ in ('ward','immune','barrier'):
  h=next(h for h in tail['hits'] if h[0]==2)
  assert h[2]-h[3]==(14 if typ=='barrier' else 0)
  assert h[4]-h[5]==(14 if typ=='ward' else 0)
  assert next(u for u in tail['units'] if u[0]==2)[6] or typ!='ward'
 if typ in ('absent','stun','move'):assert not tail['hits'] and not tail['burn'],label
 if typ=='normal':assert pose==0 and tail['norm'],label
 if typ=='lite':assert pose==0,label
 metrics[typ]=metrics.get(typ,0)+1
assert metrics=={'full':8,'normal':4,'lite':4,'move':2,'absent':2,'stun':2,'ward':2,'immune':2,'barrier':2,'death':2},metrics
result={'cases':len(A),'equalGameplaySteps':rows,'types':metrics,'casesEvidence':route}
if len(sys.argv)>3:Path(sys.argv[3]).write_text(json.dumps(result,separators=(',',':'))+'\n')
print({k:v for k,v in result.items() if k!='casesEvidence'})
