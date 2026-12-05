from pathlib import Path
import hashlib,json
B,C=[json.loads((Path(f)/'traces.json').read_text()) for f in ('base','final')]
assert len(B)==len(C)==11
def game(t):return {k:v for k,v in t.items() if k not in ('rx','painted','drawFace')}
out=[]
for a,b in zip(B,C):
 assert a['label']==b['label'] and a['init']==b['init'] and a['errors']==b['errors']==[]
 x,y=a['trace'],b['trace']
 assert list(map(game,x))==list(map(game,y)),b['label']
 last=y[-1];frame=next((i for i,t in enumerate(y) if t['hits']),None)
 before=x[frame] if frame is not None else None
 after=y[frame] if frame is not None else None
 out.append({'case':b['label'],'ticks':len(y),'hits':last['hits'],'phase_at_hit':after['phase'] if after else None,'old_faces':before['painted'] if before else [],'new_faces':after['painted'] if after else [],'reactions':after['rx'] if after else []})
Path('results.json').write_text(json.dumps({'candidate_sha256':hashlib.sha256(Path('candidate-final.html').read_bytes()).hexdigest(),'records':out},indent=2)+'\n')
print('8 paired backstab paths + 3 edge cases: HP, positions, attack timing, direction logic and effects identical.')
for a in out[:2]:print(a['case'],a['old_faces'],a['new_faces'],a['reactions'])
