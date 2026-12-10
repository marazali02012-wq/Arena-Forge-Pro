from pathlib import Path
import json,sys
d=json.loads((Path(sys.argv[1])/'result.json').read_text())
assert d['sha']==sys.argv[2]
o={}
for k,r in d['rows'].items():
 E=r['end'];B,A=r['totals']
 assert len(E['ends'])==1 and E['ends'][0]['mode'] in ('arena','duel') and E['ends'][0]['v'] in ('win','lose','loss','draw'),(k,E['ends'])
 assert sum(A[i]-B[i] for i in (0,1))==1, (k,B,A)
 assert not r['errors'] and not E['errors'] and r['lanes']==[0,1,2]
 assert any(h[0][0]<39819 or h[0][1]<39819 for _,*h in r['timeline'])
 assert E['peak']>=3 and not r['errors']
 o[k]={'result':E['ends'][0],'portal':E['health'],'time':E['clock'],'attempts':r['attempts'],'laneSpawns':{i:sum(e[2]==i for e in E['ev']) for i in (0,1,2)},'damage':E['ends'][0]['stats'].get('damage'),'peakUnits':E['peak'],'totals':r['totals'],'renderer':E['renderer']}
print(json.dumps({'sha':d['sha'],'rows':o},ensure_ascii=False,indent=2))
