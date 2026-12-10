from pathlib import Path
import json,sys
a,b,c=[json.loads(Path(x).read_text()) for x in sys.argv[1:]]
assert a['sha']==c['sha']=='d14bde9285703c804d2bc13d0a172b98a91c107b157fafe464a28e0bcc26cee7'
assert b['sha']=='876fce3f8a32b1f666a07d6903bc03415659934f4a2d1e99f0a40605deb7252a'
A,B=[{r['key']:r for r in x['runs']} for x in (a,b)]
assert A.keys()==B.keys() and len(A)==8
keys=('t','stones','alive','hp','xs','phase','jaw','captive','pulls','travel','targetDead','offset','attacks','portal','err','frames')
F='saturate(1.25) contrast(1.14) brightness(1.09)'
summary={}
for k,r in A.items():
 q=B[k]; n=0
 for x,y in zip(r['steps'],q['steps'],strict=True):
  assert [x[i] for i in keys]==[y[i] for i in keys],k
  assert x['filterAfter']==y['filterAfter']=='none'
  assert all(p=='none' for p in x['paints'])
  assert len(x['paints'])==len(y['paints'])
  if F in y['paints']:
   assert [f['state'] for f in y['frames']]==['walk'],(k,y['frames'])
   n+=y['paints'].count(F)
  else: assert all(p=='none' for p in y['paints'])
 if r['scenario']=='transition':
  assert n and q['steps'][-1]['attacks']==[2,0]
 else: assert n==0 and q['steps'][-1]['hp']==[0,3000] and any(s['stones'] for s in q['steps'])
 summary[k]={'ticks':len(q['steps']),'filteredCalls':n,'endHP':q['steps'][-1]['hp'],'endAttackCounts':q['steps'][-1]['attacks'],'engine':q['renderer']}
assert all(v['renderer']['mode']=='2d' and not v['renderer']['activeGL'] and v['renderer']['drawCalls']==0 for v in c['runs'])
print(json.dumps({'source':a['sha'],'renderProbe':b['sha'],'rows':summary,'nativeAttempt':[{k:v[k] for k in ('key','renderer')} for v in c['runs']]},ensure_ascii=False,indent=2))
