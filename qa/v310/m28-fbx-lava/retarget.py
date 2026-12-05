from pathlib import Path
import sys,json
a,b=map(Path,sys.argv[1:]);d=json.loads(a.read_text());assert d['fps']==30 and d['sha256']=='b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4'
j=d['actions']['Ranged_Magic_Summon'];assert j['first']==1 and j['last']==130
frames=j['values'][72:130];base=frames[0];o=[]
for i,r in enumerate(frames):
 h=r['hips'];c=r['chest'];L=r['handslot.l'];R=r['handslot.r'];l=base['handslot.l'];w=base['handslot.r']
 out=[i,68+69*(l[1]-L[1]),170-66*(L[2]-l[2]),0,184+80*(w[1]-R[1]),175-74*(R[2]-w[2]),(base['hips'][2]-h[2])*28,(h[1]-c[1])*50,.50*min(1,i/9,(len(frames)-1-i)/9)]
 o.append([round(x,5) for x in out])
b.write_text(json.dumps(o,separators=(',',':'))+'\n')
