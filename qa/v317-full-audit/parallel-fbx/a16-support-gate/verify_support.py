import json,sys
from pathlib import Path
j=json.loads(Path(sys.argv[1]).read_bytes())
assert j['sha']==sys.argv[2] and len(j['runs'])==48
result={}
for z in j['runs']:
 k=z['key']; r=z['steps']; sc=z['scenario']; assert len(r)==176
 start=r[0]; last=r[-1]
 delta={str(b['uid']):b['hp']-a['hp'] for a,b in zip(start['allies'],last['allies'],strict=True)}
 expect={'priority':702,'wind-depart':703,'cast-depart':None,'none':None}[sc]
 plot={x['uid'] for row in r for x in row['allies'] if x['vine']>row['t']}
 win={x['target'] for x in r if x['phase']==1}
 cast={x['target'] for x in r if x['phase']==2}
 assert all(t['caster'][:2]==[3000,3000] and t['portal']==[39819,39819] for t in r),k
 assert all(not t['err'] for t in r)
 assert plot==({expect} if expect else set()),(k,plot)
 assert {int(uid) for uid,d in delta.items() if d!=0}==({expect} if expect else set()),(k,delta)
 if expect: assert delta[str(expect)]>0
 if sc=='none': assert not win and not cast
 if sc=='priority': assert win==cast=={702}
 if sc=='wind-depart': assert win=={702} and cast=={703} and last['shifted']
 if sc=='cast-depart': assert win==cast=={702} and last['shifted']
 result[k]={'heal_delta':delta,'vines':sorted(plot),'wind_ids':sorted(win),'cast_ids':sorted(cast),
            'source_modes':sorted({p['mode'] for row in r for p in row['frames']})}
print(json.dumps({'sha':j['sha'],'cases':len(result),'ticks':sum(len(z['steps']) for z in j['runs']),'result':result},indent=2))
