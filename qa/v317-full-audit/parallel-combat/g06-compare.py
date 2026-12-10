from pathlib import Path
from collections import Counter
import json,sys
p=json.loads((Path(sys.argv[1])/'trace.json').read_text())
assert p['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert len(p['rows'])==4
cases={}
for k,t in p['rows'].items():
 assert len(t)==110
 s=[r['socket'] for r in t]; m=max(z['gap'] for z in s)
 a=[(i,z) for i,z in enumerate(s) if z['grip']]
 assert a and m<.01 and all(z['detachedGap']>1 for z in s),(k,m)
 assert all(len(z['bakedBow'])==1 and z['bakedBow'][0]['box'] is None and z['bowVerts']>0 and z['render']==['skin'] for z in s),k
 launches={shot[0]:shot for z in s for shot in z['arrows']}
 landed={hit[0]:hit for z in s for hit in z['resolved'] if hit[3]}
 hpChanges=[r['b']['hp']-q['b']['hp'] for q,r in zip(t,t[1:]) if r['b']['hp']!=q['b']['hp']]
 assert len(launches)>1 and landed and len(landed)==len(hpChanges)
 assert all(shot[2] is not None and shot[3] is not None for shot in launches.values())
 assert all(r['a']['phase']==0 for r in t)
 cases[k]={'heldSocketGapCssMax':m,'simulatedOffsetGapCssMin':min(z['detachedGap'] for z in s),'renderPaths':dict(Counter(j for z in s for j in z['render'])),'bowVerticesStrongWPWeight':s[0]['bowVerts'],'gripSteps':[i for i,_ in a],'launches':list(launches.values()),'landed':list(landed.values()),'hpChanges':hpChanges}
print(json.dumps({'sha':p['sha'],'rows':sum(map(len,p['rows'].values())),'cases':cases},indent=2))
