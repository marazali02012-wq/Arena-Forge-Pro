import json,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:])
data=json.loads(src.read_text())
assert data['sha256']=='7f1f8ef318b1226425714d58121b12ad90c7d80294f9ba1ca17b0ba769b9cc54' and data['fps']==30
keys={}
for label,action,end,zmax,ymax in (
    ('jab','Melee_Unarmed_Punch',37,.047,.14),
    ('forge','Melee_Unarmed_Smash',104,.16,.19),
):
 a=data['actions'][action]['values']; assert len(a)==end+1
 def sample(i):
  c=a[i]['chest'];h=a[i]['hips'];c0=a[0]['chest'];h0=a[0]['hips']
  tilt=-(.87*(c[1]-c0[1])+.13*(h[1]-h0[1]))*.119
  squat=-(.8*(c[2]-c0[2])+.2*(h[2]-h0[2]))*.166
  # Mirror is handled by drawFrame; scale/tilt are anchored on the existing feet.
  return [round(max(-.076,min(ymax,tilt)),5),round(max(-.035,min(zmax,squat)),5)]
 keys[label]=[sample(i) for i in range(end+1)]
dst.write_text(json.dumps(keys,separators=(',',':'))+'\n')
