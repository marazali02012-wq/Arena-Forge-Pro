from pathlib import Path
import json,sys
a,b=[json.loads((Path(d)/'trace.json').read_text()) for d in sys.argv[1:]]
assert a['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert b['sha']=='1c39142d26e27f4fc55ad49c5ef78831a30cbcae2182e794c04899254aefaee1'
assert len(a['runs'])==len(b['runs'])==8
o={}
for s,t in zip(a['runs'],b['runs']):
 assert s['key']==t['key']
 S,T=[q['steps'] for q in (s,t)]
 assert all({k:v for k,v in p.items() if k!='frames'}=={k:v for k,v in q.items() if k!='frames'} for p,q in zip(S,T))
 hurt=[i for i in range(1,len(S)) if S[i]['hp'][1]<S[i-1]['hp'][1]]
 if s['scenario']=='cut':
  assert not hurt and all(x['frames']==y['frames'] for x,y in zip(S,T))
  o[s['key']]={'paired':len(S),'damageEvents':hurt}
  continue
 assert hurt==[56]
 i=hurt[0]
 assert S[i-1]['hp'][1]-S[i]['hp'][1]==30 and abs(abs(S[i]['xs'][1]-S[i-1]['xs'][1])-.044)<.00001
 assert S[i]['targetStun']>S[i]['t']
 def geom(R,i):
  q=R[i]['frames'][0]
  Y=q['groundY']
  hands=[x['h'] for x in q['points']];feet=[x['f'] for x in q['points']]
  return {'handsAboveLane':[Y-h[1] for h in hands],'feetAboveLane':[Y-f[1] for f in feet],'rigKey':q['rigGrip'][0] if q['rigGrip'] else None}
 o[s['key']]={'paired':len(S),'contact':i,'damage':30,'knockback':.044,'stunSec':S[i]['targetStun']-S[i]['t'],'stock':geom(S,i),'retime':geom(T,i),'stockNext':geom(S,i+1),'retimeNext':geom(T,i+1)}
print(json.dumps(o,indent=2))
