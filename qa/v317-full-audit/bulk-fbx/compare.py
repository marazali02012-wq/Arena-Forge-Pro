from pathlib import Path
import json,sys,hashlib
D=Path(__file__).parent
pack=json.loads((D/'pack.json').read_text())
before,after=(json.loads(Path(f).read_text()) for f in sys.argv[1:3])
assert len(before['runs'])==len(after['runs'])==2
picks=set(pack['rig'])|set(pack['atlas'])
assert len(pack['actors'])==len({p['id'] for p in pack['actors']})==59
rep={'base':before['sha'],'candidate':after['sha'],'pack_sha':hashlib.sha256((D/'pack.json').read_bytes()).hexdigest(),'archived':59,'configured_new':len(picks),'existing':'af37_orman_okcu','runs':[]}
for x,y in zip(before['runs'],after['runs']):
 assert x['w']==y['w'] and x['team']==y['team'] and not (x['errors'] or y['errors'])
 confirmed={id for id,r in y['visual'].items() if any(r[m]['paint'] for m in ('normal','release','special'))}
 assert len(x['visual'])==len(y['visual'])==59
 assert confirmed==picks,(confirmed-picks,picks-confirmed)
 assert all(not (r['stunned']['paint'] or r['idle']['paint']) for r in y['visual'].values())
 assert all(not r[m]['paint'] for r in x['visual'].values() for m in ('normal','release','special'))
 actual=[]
 def mechanics(r):return {k:v for k,v in r.items() if k not in ('paint',)}
 for k in x['real']:
  a,b=x['real'][k],y['real'][k]
  assert len(a)==len(b)==100
  assert all(mechanics(m)==mechanics(n) for m,n in zip(a,b)),(y['w'],k,next((i for i,(m,n) in enumerate(zip(a,b)) if mechanics(m)!=mechanics(n)),None))
  assert b[-1]['h']<3000 and b[-1]['hit']>0
  actual.append({'id':k,'hits':b[-1]['hit'],'hp_loss':3000-b[-1]['h'],'painted_frames':sum(r['paint'] for r in b)})
 rep['runs'].append(dict(width=y['w'],team=y['team'],roster_scanned=59,new_render_routes=len(confirmed),mechanical_steps=600,real=actual))
print(json.dumps(rep,ensure_ascii=False,indent=2))
