from pathlib import Path
import json,sys
p=json.loads((Path(sys.argv[1])/'trace.json').read_text())
assert p['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert len(p['rows'])==4
o={}
for k,tr in p['rows'].items():
 assert len(tr)==85
 assert all(x['n']==9 and [u[0] for u in x['order']]==[702,701,703] and x['paths']==[[702,'atlas-canvas'],[701,'rig-canvas'],[703,'atlas-canvas']] for x in tr)
 a=min(enumerate(tr),key=lambda q:max(abs(q[1]['a']['x']-q[1][tag]['x']) for tag in ('b','c')))
 assert abs(a[1]['a']['vis'][2]-87.17616)<0.002
 d=[abs(a[1]['a']['x']-a[1][tag]['x']) for tag in ('b','c')]
 assert max(d)<.022
 o[k]={'step':a[0], 'footOrder':a[1]['order'],'size':a[1]['a']['vis'][2],'worldDx':d,'path':a[1]['paths'],'portal':a[1]['portal']}
print(json.dumps(o,indent=2))
