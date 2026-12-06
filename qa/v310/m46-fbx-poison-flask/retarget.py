import json,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:]);j=json.loads(src.read_text())
assert j['fps']==30 and j['sha256']=='0a3420d6cbbf00694e625d84e55c2afbf0a7284c4280c46642f62f066dbd3950'
a=j['actions']['Use_Item']['values'];assert len(a)==49
base=json.loads(Path(sys.argv[3]).read_text()) if len(sys.argv)>3 else [100,155,188,125]
ref=a[0];cl=lambda n,l,u:max(l,min(u,n))
rows=[]
for i,r in enumerate(a):
 def d(k,y):return (r[k][y]-r['hips'][y])-(ref[k][y]-ref['hips'][y])
 l='handslot.l';right='handslot.r'
 rows.append([round(j,6) for j in (i,base[0]+cl(-d(l,1)*48,-16,24),base[1]+cl(-d(l,2)*54,-19,9),0,
    base[2]+cl(-d(right,1)*93,-15,24),base[3]+cl(-d(right,2)*78,-36,11),0,0,min(.86,i*.18,(48-i)*.12))])
dst.write_text(json.dumps(rows,separators=(',',':'))+'\n')
