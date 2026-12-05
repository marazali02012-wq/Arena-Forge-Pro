"""Project the source bow support and draw wrists into normalized channels; the game solves the existing elbows."""
import json,sys
from pathlib import Path
s=json.loads(Path(sys.argv[1]).read_text())
assert s['sha256']=='b02f8ddb094da36c458b23cba89ab9c4ee796153c1e8bf2eb89ade22333a3184' and s['fps']==30
seq=[(-1,1,0),(-.87,2,.26),(-.71,3,.54),(-.53,4,.83),(-.36,5,1),(-.24,9,1),(-.15,11,1),(-.07,13,1),(0,14,1),
     (.13,15,.95),(.29,17,.81),(.47,20,.62),(.63,23,.4),(.80,27,.18),(1,31,0)]
r=[]
for t,k,w in seq:
 v=s['frames'][k-1]; h=v['Body'];b=v['handSlotLeft']; d=v['handSlotRight']
 r.append([round(q,6) for q in (t,h[1]-b[1],b[2]-h[2],h[1]-d[1],d[2]-h[2],w)])
Path('bow-keys.json').write_text(json.dumps({'sourceSHA256':s['sha256'],'releaseFrame':14,'frames':[k for t,k,w in seq],'keys':r},separators=(',',':'))+'\n')
