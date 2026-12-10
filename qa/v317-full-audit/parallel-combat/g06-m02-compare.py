from pathlib import Path
import json,sys
p=json.loads((Path(sys.argv[1])/'trace.json').read_text())
assert p['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert len(p['rows'])==4
cases={}
for k,t in p['rows'].items():
 assert len(t)==110
 s=[r['socket'] for r in t]
 phases={str(i):[j for j,r in enumerate(t) if r['a']['phase']==i] for i in range(4)}
 assert all(phases.values()) and all(z['render']==['skin'] for z in s),k
 assert all(z['shield'] and z['shield']['h']==z['side'] and z['bowVerts']>0 and z['gap']<.01 and z['detachedGap']>1 for z in s),k
 gain=[i for i,r in enumerate(t) if r['ward'] and r['absorb']>0 and (i==0 or t[i-1]['absorb']<=0)]
 assert gain and any(r['dr']==.40 and r['absorb']>0 for r in t)
 assert any(r['a']['phase']==0 and r['a']['hit']>(t[i-1]['a']['hit'] if i else 0) for i,r in enumerate(t)),k
 cases[k]={'shieldSide':s[0]['side'],'weightedShieldVertices':s[0]['bowVerts'],'phases':{str(k2):len(v) for k2,v in phases.items()},'firstShieldStep':gain[0],'initialAbsorbedPool':t[gain[0]]['absorb'],'gapByPhaseCssMax':{k2:max(s[i]['gap'] for i in v) for k2,v in phases.items()},'qaOffsetCssMin':min(z['detachedGap'] for z in s)}
print(json.dumps({'sha':p['sha'],'rows':440,'cases':cases},indent=2))
