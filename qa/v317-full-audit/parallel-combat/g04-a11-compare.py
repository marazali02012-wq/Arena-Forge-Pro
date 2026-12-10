from pathlib import Path
import json,sys
a,b=[json.loads((Path(d)/'trace.json').read_text()) for d in sys.argv[1:]]
assert a['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert b['sha']=='7163b42a968aaa2446d7cd8ecb5d948c551374ec223cad438d7fb8e524f78241'
assert len(a['runs'])==len(b['runs'])==8
o={}
for s,t in zip(a['runs'],b['runs']):
 assert s['key']==t['key']
 S,T=[q['steps'] for q in (s,t)]
 assert all({k:v for k,v in p.items() if k!='frames'}=={k:v for k,v in q.items() if k!='frames'} for p,q in zip(S,T))
 def f(x):return [(r['state'],r['frame']) for r in x['frames']]
 if s['scenario']=='overlap':
  assert [f(x) for x in S]==[f(y) for y in T]
  hurt=[i for i in range(1,len(S)) if S[i]['hp'][0]<S[i-1]['hp'][0]]
  assert len(hurt)>=2 and all(f(S[i])[0][0]=='attack' for i in hurt)
  assert S[-1]['attacks'][0]>=2 and S[-1]['hp'][1]<3000
  o[s['key']]={'paired':len(S),'incomingAt':hurt,'poseAtIncoming':[f(S[i]) for i in hurt],'attacks':S[-1]['attacks'],'HP':S[-1]['hp']}
 else:
  assert [i for i in range(1,len(S)) if S[i]['hp'][0]<S[i-1]['hp'][0]]==[12]
  idle=[i for i,x in enumerate(S) if f(x) and f(x)[0][0]=='hurt']
  assert len(idle)==3 and all(f(S[i])==[('hurt',0)] and f(T[i])==[('hurt',1)] for i in idle)
  o[s['key']]={'paired':len(S),'hurtIndices':idle,'stock':'F0','alternative':'F1'}
print(json.dumps(o,indent=2))
