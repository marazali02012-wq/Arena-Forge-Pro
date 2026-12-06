import json
from pathlib import Path
H=Path(__file__).parent;j=json.loads((H/'bones.json').read_text())
assert j['fps']==30 and j['sha256']=='b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4'
a,r=[j['actions']['Ranged_2H_'+k]['values'] for k in ['Aiming','Reload']]
assert len(a)==len(r)==49
b=a[0];nc=98
c=lambda x,l,h:max(l,min(h,x))
o=[]
for i,f in enumerate(a+r):
 def d(k,v):return (f[k][v]-f['hips'][v])-(b[k][v]-b['hips'][v])
 o.append([round(e,6) for e in (i,82+c(-d('handslot.r',1)*43,-13,13),155+c(-d('handslot.r',2)*58,-26,8),0,185+c(-d('handslot.l',1)*59,-8,27),148+c(-d('handslot.l',2)*60,-31,5),0,0,min(.76,i*.083,(nc-1-i)*.047))])
(H/'keys.json').write_text(json.dumps(o,separators=(',',':'))+'\n')
