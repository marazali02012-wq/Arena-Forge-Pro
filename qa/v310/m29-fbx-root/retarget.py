from pathlib import Path
import json,sys
a,b=map(Path,sys.argv[1:]);d=json.loads(a.read_text());assert d['fps']==30 and d['sha256']=='91d5c31678fa291571f82abb029fde5c14fdd5932a1569c3afaa5e9602bebf94'
res={}
for k,n in [('root','Idle_2_HeadLow'),('strike','Attack')]:
 t=d['actions'][n];rows=t['frames'];rest=rows[0];out=[]
 for i,r in enumerate(rows):
  c=r['Torso3'];v=r['Head'];r0=rest['Torso3'];v0=rest['Head']
  # Side-on pitch/height only. FBX jumps and root translations are not imported.
  lean=-(.20*(v[1]-v0[1])+.43*(c[1]-r0[1]))*.26
  low=(.72*(v0[2]-v[2])+.28*(r0[2]-c[2]))*.17
  out.append([round(max(-.065,min(.086,lean)),5),round(max(-.028,min(.145,low)),5)])
 res[k]=out
b.write_text(json.dumps(res,separators=(',',':'))+'\n')
