import json,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:]);j=json.loads(src.read_text())
assert j['fps']==30 and j['sha256']=='cb29702957265c4db3b888f75a504ec07021f37f973d8ed5c683e42b057f50f2'
a=j['actions']['EXPERIMENTAL_Medium_Transform']['values'];assert len(a)==31
ref=a[0];cl=lambda n,l,u:max(l,min(u,n))
rows=[]
for i,r in enumerate(a):
 def d(k,y):return (r[k][y]-r['hips'][y])-(ref[k][y]-ref['hips'][y])
 l='handslot.l';right='handslot.r'
 rows.append([round(j,6) for j in (i,77+cl(-d(l,1)*61-d(l,0)*18,-13,32),163+cl(-d(l,2)*83+d(l,1)*54,-31,9),0,
    170+cl(-d(right,1)*47+d(right,0)*26,-17,20),133+cl(-d(right,2)*65+d(right,1)*32,-25,13),0,0,min(.84,i*.2,(30-i)*.21))])
dst.write_text(json.dumps(rows,separators=(',',':'))+'\n')
