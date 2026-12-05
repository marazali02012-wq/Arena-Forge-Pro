from pathlib import Path
import json,math
p=Path(__file__).parent
tracks={}
for f,k,ks,scale in [
 ('tools','Pickaxing',[(0,48),(6,54),(12,59),(15,64),(20,71),(24,77),(32,90)],(.27,.27)),
 ('melee','Melee_2H_Slam',[(0,1),(8,11),(13,20),(16,28),(17,32),(21,38),(27,57),(32,76)],(.09,.10))]:
 data=json.loads((p/(f+'-samples.json')).read_text()); a=data['actions'][k]['values']
 def ch(x):
  h=x['hips'];top=x['head'];w=x['wrist.r'];l=x['wrist.l']
  n=max(.1,abs(top[2]-h[2]))
  return ((top[1]-h[1])/n,top[2],(l[2]+w[2])/2-h[2])
 src=[ch(t) for t in a]; base=src[ks[0][1]-1]; rows=[]
 for s in range(33):
  (x,i),(y,j)=next((m,n) for m,n in zip(ks,ks[1:]) if m[0]<=s<=n[0])
  pos=(i-1)+(j-i)*(s-x)/(y-x); k0=math.floor(pos); t=pos-k0
  ar=[m+(n-m)*t for m,n in zip(src[k0],src[k0+1])]
  lean=max(-.16,min(.16,-(ar[0]-base[0])*scale[0]-(ar[2]-base[2])*scale[0]*.12))
  yscale=max(-.07,min(.13,-(ar[1]-base[1])*scale[1]))
  w=min(1,s/3,(32-s)/5)
  rows.append([round(lean*w,4),round(yscale*w,4)])
 tracks['normal' if f=='tools' else 'slam']=rows
(p/'keys.json').write_text(json.dumps(tracks,separators=(',',':'))+'\n')
