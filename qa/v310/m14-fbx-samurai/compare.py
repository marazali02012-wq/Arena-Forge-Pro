from pathlib import Path
import json
cases=('', '-stun','-late','-ranged','-lite')
all=[]
atlas=None; poses=0
for case in cases:
 A,B=[json.loads(Path(d+case,'results.json').read_text()) for d in ('before','after')]
 assert len(A)==len(B)==(6 if case else 16),case
 summary=dict(variant=case[1:] or 'real counter and normal',pairs=len(A),ticks=0,rawCounter=0,normal=0,rawIncoming=0,oldClash=0,newClash=0,specialPaint=0,normalPaint=0)
 for a,b in zip(A,B):
  assert a['label']==b['label']
  assert len(a['trace'])==len(b['trace'])
  for x,y in zip(a['trace'],b['trace']):
   for k in ('hp','dhp','tx','tcd','dr','incoming','t','x','p','prog','lane','normal','hits','events','errors','counter','reduction'):
    assert x[k]==y[k],(case,b['label'],k,x[k],y[k])
   summary['ticks']+=1
   summary['oldClash']+=bool(x['overlap'] or x['titleClash'])
   summary['newClash']+=bool(y['overlap'] or y['titleClash'])
   poses+=bool(y['pose'])
   assert y['rig'] and len(y['rig'])==2,(b['label'],y['t'])
   if atlas is None:atlas=y['rig']
   else:assert y['rig']==atlas
   summary['specialPaint']+=any(v[-1] is True for v in y['paint'])
   summary['normalPaint']+=any(v[-1] is False for v in y['paint'])
  last=b['trace'][-1]; summary['rawCounter']+=len(last['hits']);summary['normal']+=len(last['normal']);summary['rawIncoming']+=len(last['incoming'])
  if case!='-lite' and last['hits']:assert any(v[-1] is True for x in b['trace'] for v in x['paint']),b['label']
  if case and case!='-lite':assert not last['hits']
  if case in ('-ranged','-stun'):
   assert last['reduction'][0][3]>last['reduction'][0][0] and last['reduction'][0][1]==last['reduction'][0][2]
  if case=='-ranged':assert last['reduction'][0][-1]==3
  if case=='-late':
   assert last['reduction'][0][3]>0 and last['reduction'][0][3]<=last['reduction'][0][0]

  if case=='-lite':assert not any(x['paint'] for x in b['trace'])
  if not case and last['normal']:assert any(v[-1] is False for x in b['trace'] for v in x['paint']),b['label']
 all.append(summary)
assert poses and atlas
Path('results.json').write_text(json.dumps({'matrix':all,'fbxPoseTicks':poses,'rigidWeaponPixels':atlas},indent=2)+'\n')
print(json.dumps(all))
