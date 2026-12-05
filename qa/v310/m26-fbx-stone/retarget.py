from pathlib import Path
import json,sys,math
a,b=map(Path,sys.argv[1:])
j=json.loads(a.read_text());assert j['sha256']=='4a8cac621c9595f4ccb19c16e4bb590014c01b4b2994674122b0caf2b74de58d' and j['fps']==30
D=j['actions'];K={}
cl=lambda x,lo,hi:max(lo,min(hi,x))
for k,src in [('normal','Punch'),('slam','Weapon')]:
 row=D[src];keys=[]
 for i,r in enumerate(row):
  q=i
  W=0 if i==26 else .54*min(1,i/4,(26-i)/5)
  if k=='slam':
   h0=row[0]['left'];h=r['left'];T=D['Jump_Land'];land=max(0,min(11,i-8))
   drop=max(0,T[0]['hips'][2]-T[land]['hips'][2])*min(1,(26-i)/6)
   right=[199+cl((h0[1]-h[1])*29,-31,40),155-(h[2]-h0[2])*43+drop*31]
   z=r['right'];L=[45+cl((row[0]['right'][1]-z[1])*17,-25,28),155-cl((z[2]-row[0]['right'][2])*24,-7,26)+drop*7]
   dy=cl(drop*44-(r['hips'][2]-row[0]['hips'][2])*11,-4,25)
   lean=cl((right[0]-197)*.40-4-(h[2]-h0[2])*8,-16,17)
  else:
   h0=row[0]['right'];h=r['right'];z=r['left'];z0=row[0]['left']
   right=[200+cl((h0[1]-h[1])*36,-42,37),155-cl((h[2]-h0[2])*35,-8,48)]
   L=[45+cl((z0[1]-z[1])*21,-23,21),155-cl((z[2]-z0[2])*29,-10,25)]
   dy=cl((row[0]['hips'][2]-r['hips'][2])*44,-6,4)
   lean=cl((right[0]-200)*.31,-13,13)
  keys.append([round(n,5) for n in [q,*L,0,*right,dy,lean,W]])
 K[k]=keys
b.write_text(json.dumps(K,separators=(',',':'))+'\n')
