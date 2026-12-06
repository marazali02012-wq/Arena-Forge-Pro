import json,sys
from pathlib import Path
a=json.loads(Path(sys.argv[1]).read_text()); b=a['actions']['Ranged_Magic_Spellcasting_Long']['values']; assert a['fps']==30 and len(b)==77 and a['sha256']=='b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4'
cl=lambda x,l,h:max(l,min(h,x))
out=[]
for v in b:
 r,l,h=v['handslot.r'],v['handslot.l'],v['hips'];start=b[0];base=start['handslot.r'];bh=start['hips']
 reach=(r[1]-h[1])-(base[1]-bh[1]);lift=(r[2]-h[2])-(base[2]-bh[2])
 spread=sum((i-j)**2 for i,j in zip(r,l))**.5
 out.append([round(j,5) for j in [cl(-reach*.37,-.13,.18),cl(lift*.49,-.18,.23),cl(spread,.16,.91)]])
Path(sys.argv[2]).write_text(json.dumps(out,separators=(',',':'))+'\n')
