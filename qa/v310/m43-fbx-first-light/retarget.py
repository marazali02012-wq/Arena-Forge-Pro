import json,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:]);j=json.loads(src.read_text())
assert j['fps']==30 and j['sha256']=='7a75d775e966f28e0d365147c3cd844d3641b40fa97bc591f33b9fc609463142'
a=j['actions']['Cheering']['values'];assert len(a)==51
ref=a[0];cl=lambda n,l,u:max(l,min(u,n))
rows=[]
for i,r in enumerate(a):
 def d(k,y):return (r[k][y]-r['hips'][y])-(ref[k][y]-ref['hips'][y])
 l='handslot.l';right='handslot.r'
 rows.append([round(j,6) for j in (i,76+cl(-d(l,1)*26,-8,14),177+cl(-d(l,2)*29,-24,8),0,
    156+cl(-d(right,1)*46,-12,19),150+cl(-d(right,2)*57,-42,9),0,0,min(.84,i*.21,(50-i)*.15))])
dst.write_text(json.dumps(rows,separators=(',',':'))+'\n')
