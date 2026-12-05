from pathlib import Path
import json
groups=('','-normal','-range','-stun','-behind','-immune','-blocked','-shield','-lite')
summaries=[]
for suffix in groups:
 a,b=[json.loads(Path(d+suffix,'results.json').read_text()) for d in ('before','final')]
 expected=16 if not suffix else 8 if suffix=='-normal' else 6
 assert len(a)==len(b)==expected,(suffix,len(a),len(b))
 row=dict(scenario=suffix[1:] or 'three lanes and two teams',pairs=expected,ticks=0,normal=0,special=0,depthLayers=[0,0,0],oldClash=0,newClash=0)
 for m,n in zip(a,b):
  assert m['label']==n['label']
  assert len(m['trace'])==len(n['trace'])
  for x,y in zip(m['trace'],n['trace']):
   for k in ('byId','hp','absorb','foeX','altX','t','x','p','prog','lane','normal','hits','events','errors'):
    assert x[k]==y[k],(suffix,m['label'],k,x[k],y[k])
   assert y['rig']==3164
   row['ticks']+=1
   for v in y['rendered']:row['depthLayers'][v[5]]+=1
   row['oldClash']+=bool(x['overlap'] or x['titleClash'])
   row['newClash']+=bool(y['overlap'] or y['titleClash'])
  row['normal']+=len(n['trace'][-1]['normal'])
  row['special']+=len(n['trace'][-1]['hits'])
 assert row['newClash']<=row['oldClash'],row
 summaries.append(row)
Path('results.json').write_text(json.dumps(dict(matrix=summaries,totalPairs=sum(x['pairs'] for x in summaries),totalTickPairs=sum(x['ticks'] for x in summaries)),indent=2)+'\n')
print(Path('results.json').read_text())
