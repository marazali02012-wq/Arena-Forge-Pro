import json
from pathlib import Path
a,b=(json.loads(Path(f'/tmp/m18-{k}-entry/results.json').read_text()) for k in ('base','final'))
assert len(a)==len(b)==2
out={}
for x,y in zip(a,b):
 assert x['init']==y['init']
 falls=0;glyphs=0;maxdy=0
 for p,q in zip(x['trace'],y['trace']):
  for k in ('t','units','fallen','hidden','hasArt','stealth','first','alive','errors'):assert p[k]==q[k],k
  assert len(p['visuals'])==len(q['visuals'])
  for i,j in zip(p['visuals'],q['visuals']):
   assert {k:v for k,v in i.items() if k!='y'}=={k:v for k,v in j.items() if k!='y'}
   maxdy=max(maxdy,abs(i['y']-j['y']))
   glyphs+=i['key']=='grave'
   falls+=i['key'] in ('summon_circle','summon_circle_red')
 assert falls and glyphs and x['trace'][-1]['fallen']==[]
 out[x['team']]=dict(frames=len(x['trace']),entry=falls,grave=glyphs,maxY=maxdy)
print(json.dumps(out))
Path('entry-proof.json').write_text(json.dumps(out,indent=2)+'\n')
