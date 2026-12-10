from pathlib import Path
import json,sys
a,b=map(Path,sys.argv[1:3])
x=json.loads((a/'trace.json').read_text());y=json.loads((b/'trace.json').read_text())
assert x['rows'].keys()==y['rows'].keys()
summary={'stock':x['sha'],'candidate':y['sha'],'cases':len(x['rows']),'ticks':0,'stockReverse':0,'candidateReverse':0,'casesDetailed':[]}
def rev(ms):
 return sum(m['kind']=='flight' and (m['B'][0]-m['A'][0])*m['d']<0 for m in ms)
for k,left in x['rows'].items():
 right=y['rows'][k]; assert len(left)==len(right)
 c={'case':k,'stockReverse':0,'candidateReverse':0,'minTargetHP':min(q['hp'][1] for q in left)}
 for r,t in zip(left,right):
  rr=r.pop('marks');tt=t.pop('marks')
  assert r==t,(k,r,t)
  assert [m['kind'] for m in rr if m['kind']!='head']==[m['kind'] for m in tt if m['kind']!='head'],(k,rr,tt)
  c['stockReverse']+=rev(rr);c['candidateReverse']+=rev(tt);summary['ticks']+=1
 assert c['stockReverse']==2 and c['candidateReverse']==0,k
 summary['casesDetailed'].append(c);summary['stockReverse']+=c['stockReverse'];summary['candidateReverse']+=c['candidateReverse']
assert summary['cases']==36 and summary['ticks']==3024
print(json.dumps(summary,indent=2))
