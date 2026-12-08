from pathlib import Path
import json,sys,statistics
p=Path(sys.argv[1]);out=[]
for a in json.loads(p.read_text()):
 for side in range(2):
  q=[]
  for i,(u,v) in enumerate(zip(a['trace'],a['trace'][1:])):
   start=(u['p']+side*.5)%1;end=(v['p']+side*.5)%1
   if start<end<v['sf'] and min(u['walk'],v['walk'])>.97:
    q.append((v['feet'][side][0]-u['feet'][side][0],v['feet'][side][1]-u['feet'][side][1]))
  assert len(q)>20
  out.append({'width':a['w'],'team':a['team'],'leg':side,'samples':len(q),'maxX':max(abs(x) for x,_ in q),'medianX':statistics.median(abs(x) for x,_ in q),'maxY':max(abs(y) for _,y in q)})
print(json.dumps(out,indent=2))
