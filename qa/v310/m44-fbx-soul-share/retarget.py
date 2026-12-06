import json,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:]);j=json.loads(src.read_text())
assert j['fps']==30 and j['sha256']=='cb29702957265c4db3b888f75a504ec07021f37f973d8ed5c683e42b057f50f2'
a=j['actions']['Skeletons_Awaken_Standing']['values'];assert len(a)==31
ref=a[0];cl=lambda n,l,u:max(l,min(u,n))
rows=[]
for i,r in enumerate(a):
 def d(k,y):return (r[k][y]-r['hips'][y])-(ref[k][y]-ref['hips'][y])
 l='handslot.l';right='handslot.r'
 rows.append([round(j,6) for j in (i,82+cl(-d(l,1)*84,-19,40),163+cl(-d(l,2)*84,-43,9),0,
    173+cl(-d(right,1)*42,-15,18),132+cl(-d(right,2)*49,-27,10),0,0,min(.85,i*.17,(30-i)*.155))])
dst.write_text(json.dumps(rows,separators=(',',':'))+'\n')
