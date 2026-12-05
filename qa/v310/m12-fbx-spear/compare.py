from pathlib import Path
import json,math
pairs=[];poses=0;rigids=set(); max_len_error=0
for case in ('','-range','-dead','-stun','-shield','-normal','-lite'):
 a,b=(json.loads(Path(d+case,'results.json').read_text()) for d in ('before','accepted'))
 assert len(a)==len(b)==(16 if not case else 8 if case=='-normal' else 6),case
 metrics={'ticks':0,'normal':0,'special':0,'fxTicks':0,'firstFx':0,'secondFx':0,'titleBefore':0,'titleAfter':0}
 for x,y in zip(a,b):
  assert x['label']==y['label']
  assert len(x['trace'])==len(y['trace'])
  for v,w in zip(x['trace'],y['trace']):
   for key in ('hp','absorb','foeX','altX','t','x','p','prog','lane','normal','hits','events','errors'):
    assert v[key]==w[key],(case,x['label'],key,v[key],w[key])
   metrics['ticks']+=1
   if w['pose']:poses+=1
   if w['rig']:rigids.add(w['rig'])
   if w['ends']:
    d=math.dist(*w['ends'])/abs(w['scale'])
    err=abs(d-math.hypot(198-152,48-225))
    max_len_error=max(max_len_error,err)
    assert err<.04,(x['label'],err)
   metrics['titleBefore']+=bool(v['overlap'] or v['titleClash'])
   metrics['titleAfter']+=bool(w['overlap'] or w['titleClash'])
   if w['rendered']:metrics['fxTicks']+=1
   metrics['firstFx']+=any(not v[5] and not (len(v)>6 and v[6]) for v in w['rendered'])
   metrics['secondFx']+=any(v[5] for v in w['rendered'])
  l=y['trace'][-1];metrics['normal']+=len(l['normal']);metrics['special']+=len(l['hits'])
  if case=='-lite':assert not any(z['rendered'] for z in y['trace'])
  if case not in ('-normal','-lite'):assert any(z['rendered'] for z in y['trace'])
  if case in ('-range','-dead','-stun'):assert not any(q[5] for z in y['trace'] for q in z['rendered'])
  if case in ('','-shield'):assert any(q[5] for z in y['trace'] for q in z['rendered'])
  if case=='-normal':assert any(q[-1] is True and len(q)>6 for z in y['trace'] for q in z['rendered'])
 pairs.append({'mode':case[1:] or 'two special strikes and target swap','pairs':len(a),**metrics})
assert len(rigids)==1 and max_len_error>0 and poses
Path('results.json').write_text(json.dumps({'scenarios':pairs,'realFBXPoseTicks':poses,'originalSpearPixels':list(rigids),'worstLengthErrorAtlasPx':max_len_error},indent=2)+'\n')
print(Path('results.json').read_text())
