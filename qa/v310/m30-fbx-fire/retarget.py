from pathlib import Path
import sys,json
src,out=map(Path,sys.argv[1:]);d=json.loads(src.read_text());assert d['fps']==30 and d['sha256']=='b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4'
a=d['actions']['Ranged_Magic_Shoot'];assert [a['first'],a['last']]==[1,29]
rows=a['values'];base=rows[0];keys=[]
for i,row in enumerate(rows):
 l,r=row['handslot.l'],row['handslot.r'];bl,br=base['handslot.l'],base['handslot.r']
 k=[i,76+65*(bl[1]-l[1]),171-64*(l[2]-bl[2]),0,176+76*(br[1]-r[1]),172-70*(r[2]-br[2]),0,0,.58*min(1,i/4,(len(rows)-1-i)/5)]
 keys.append([round(x,5) for x in k])
out.write_text(json.dumps(keys,separators=(',',':'))+'\n')
