import json
from pathlib import Path
h=Path(__file__).parent
j=json.loads((h/'actions.json').read_text())
assert j['fps']==30 and j['sha256']=='b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4'
a=j['actions']['Ranged_Magic_Raise'];assert (a['first'],a['last'])==(1,64)
clamp=lambda x,a,b:max(a,min(b,x))
base=a['values'][0]; rows=[]
for f,r in enumerate(a['values']):
 def delta(n,i):return (r[n][i]-r['hips'][i])-(base[n][i]-base['hips'][i])
 w=min(.76,f*.095,(63-f)*.105)
 row=(f,80+clamp(-delta('handslot.l',1)*58,-11,11),168+clamp(-delta('handslot.l',2)*73,-12,11),0,
      175+clamp(-delta('handslot.r',1)*67,-15,25),168+clamp(-delta('handslot.r',2)*100,-76,8),0,0,w)
 rows.append([round(x,6) for x in row])
(h/'keys.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')
