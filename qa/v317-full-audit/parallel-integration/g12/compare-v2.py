import json,os

D={}
for test,baseline,post in [('stress','stress-before','stress-v2'),('control','g12-before','g12-v2')]:
 b,a=[json.load(open(x+'/trace.json')) for x in (baseline,post)];assert b['rows'].keys()==a['rows'].keys()
 D[test]={}
 for k,pre in b['rows'].items():
  nxt=a['rows'][k]; keep=lambda x:{n:v for n,v in x.items() if n not in ('rec','seed')}
  assert list(map(keep,pre))==list(map(keep,nxt)),k
  aa,bb=[[r for v in s for r in v['rec']] for s in (pre,nxt)]
  assert len(aa)==len(bb),k
  def hit(r):
   if not r['q']:return False
   a=r['q']['r']; return any(p['l']<a['r'] and p['r']>a['l'] and p['t']<a['b'] and p['b']>a['t'] for p in r['p'])
  assert not any(map(hit,bb)),k
  assert all(r['q'] for r in bb),k
  if test=='control':assert [r['q'] for r in aa]==[r['q'] for r in bb],k
  else:assert sum(map(hit,aa))==41
  D[test][k]={'steps':len(pre),'calls':len(bb),'oldOverlap':sum(map(hit,aa)),'candidateOverlap':sum(map(hit,bb)),'omitted':sum(not r['q'] for r in bb),'firstCandidateRect':next((r['q']['r'] for r in bb if r['q']),None)}
print(json.dumps(D,indent=2))
