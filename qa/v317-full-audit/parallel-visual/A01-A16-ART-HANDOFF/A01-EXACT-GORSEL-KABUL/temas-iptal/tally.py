import json
from pathlib import Path
from collections import defaultdict
left,right=(json.loads(Path(d,'trace.json').read_text()) for d in ('seven','combined'))
assert len(left['runs'])==len(right['runs'])==20
reference={r['key']:r for r in left['runs']}
fields='t escaped wind frameText stones alive hp xs phase jaw captive pulls travel targetDead offset attacks portal'.split()
notes=defaultdict(list)
for r in right['runs']:
 a,b=reference[r['key']]['steps'],r['steps'];assert len(a)==len(b)
 diffs=[(i,k) for i,(x,y) in enumerate(zip(a,b)) for k in fields if x[k]!=y[k]]
 def events(rows):
  return dict(escape=next((i for i,t in enumerate(rows) if t['escaped']),None),firstBasicWind=next((i for i,t in enumerate(rows) if t['wind']),None),firstJaw=next((i for i,t in enumerate(rows) if t['jaw']),None),damage=[(i,x['hp']) for i,x in enumerate(rows) if i and x['hp']!=rows[i-1]['hp']],fxWithNoHP=sum(bool(x['frameText']) for x in rows) if all(t['hp']==rows[0]['hp'] for t in rows) else None,frames={k:sorted({(i,f['frame']) for i,t in enumerate(rows) for f in t['frames'] if f['state']==k}) for k in ('attack','skill')})
 post=events(b)
 notes[r['scenario']].append(dict(key=r['key'],mechanicalDiffs=diffs,stock=events(a),candidate=post))
 if r['scenario'] in ('normalMiss','specialMiss','noTarget'):
  assert not post['damage'] and not post['firstJaw'] and post['fxWithNoHP']==0,(r['key'],post)
  if r['scenario']!='noTarget':assert post['escape'] is not None,r['key']
 print(r['key'],post['escape'],post['firstBasicWind'],post['firstJaw'],post['damage'],post['fxWithNoHP'],{k:len(z) for k,z in post['frames'].items()},'diffs',len(diffs))
Path('SONUC.json').write_text(json.dumps(notes,indent=2))
