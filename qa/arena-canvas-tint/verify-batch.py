from pathlib import Path
import json,sys
p=Path(sys.argv[1]); mode=sys.argv[2]
sha='d4f3db35f3f2214f6e640c58426fa7650805f0f2213cdb60f2f8405338cf0f02'
r=[]
bad=[]
for f in sorted(p.glob(f'*/{mode}.json')):
 a=json.loads(f.read_text());d=a.get('summary') or {};out=a.get('tally') or [];seed=a.get('seed')
 def require(cond,msg):
  if not cond:bad.append([seed,msg])
 require(a.get('sha')==sha and a.get('mode')==mode,'wrong version or mode')
 require(not a.get('error') and not a.get('errors') and not d.get('errors'),'exception')
 require(len(out)==1 and d.get('playing') is False and a.get('moves'),'no clean terminal outcome')
 if mode in ('arena','flag') and seed==51150:
  deploy=[x['t'] for x in a.get('botActions',[]) if x.get('ok') and x.get('type')=='playCard']
  require(bool(deploy) and round(deploy[0],2)==5.16,'opening regression at control seed')
 r.append({'seed':seed,'seconds':d.get('time'),'outcome':out[0].get('result') if out else None,'moves':len(a.get('moves') or [])})
want={51150+i*131 for i in range(20)}
if {a['seed'] for a in r}!=want or len(r)!=20:bad.append(['batch','missing distinct seeds'])
print(json.dumps({'sha':sha,'mode':mode,'matches':r,'failures':bad},ensure_ascii=False,indent=2))
sys.exit(bool(bad))
