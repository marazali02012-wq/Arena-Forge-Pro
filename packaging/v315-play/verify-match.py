import json,sys
from pathlib import Path
root=Path(sys.argv[1]);mode=sys.argv[2];sha=sys.argv[3];rows=[]
for i in range(20):
 seed=51150+i*131
 d=json.loads((root/str(seed)/f'{mode}.json').read_text())
 assert d['sha']==sha and d['mode']==mode and d['seed']==seed and d['width']==(740 if i<10 else 800)
 assert not d.get('error') and not d['errors'] and not d['summary']['errors']
 assert not d['summary']['playing'] and len(d['tally'])==1 and d['moves']
 if mode in ('arena','flag'):
  deploy=[x['t'] for x in d.get('botActions',[]) if x.get('ok') and x.get('type')=='playCard']
  assert bool(deploy) and round(deploy[0],2)==5.16
 rows.append(dict(seed=seed,width=d['width'],terminal=d['tally'][0]['result'],moves=len(d['moves'])))
print(json.dumps(dict(sha=sha,mode=mode,count=len(rows),matches=rows),indent=2))
