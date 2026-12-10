from pathlib import Path
import json,sys
a,b=map(Path,sys.argv[1:3])
x=json.loads((a/'trace.json').read_text());y=json.loads((b/'trace.json').read_text())
assert x['rows'].keys()==y['rows'].keys()
summary={'stock':x['sha'],'candidate':y['sha'],'cases':len(x['rows']),'ticks':0,'falseStock':0,'falseCandidate':0,'retargetedCases':0}
for k,left in x['rows'].items():
 right=y['rows'][k]; assert len(left)==len(right)
 case=k.split('-')[-1]
 diff=0
 for r,t in zip(left,right):
  rr=r.pop('marks');tt=t.pop('marks')
  assert r==t,(k,r,t)
  if case=='miss':
   summary['falseStock']+=len(rr);summary['falseCandidate']+=len(tt)
  elif case=='retarget':
   assert len(rr)==len(tt),k
   for m,n in zip(rr,tt):
    x0=m.pop('x');x1=n.pop('x')
    assert m==n,(k,m,n)
    assert abs(x0-x1)>.019,(k,x0,x1)
    diff+=1
  else:assert rr==tt,(k,rr,tt)
  summary['ticks']+=1
 if case=='retarget':
  assert diff>0,k
  summary['retargetedCases']+=1
assert summary['cases']==48 and summary['ticks']==4032
assert summary['falseStock']>0 and summary['falseCandidate']==0 and summary['retargetedCases']==12
print(json.dumps(summary,indent=2))
