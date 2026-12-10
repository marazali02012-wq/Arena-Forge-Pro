from pathlib import Path
import json,sys,math
p=json.loads((Path(sys.argv[1])/'trace.json').read_text())
assert p['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert len(p['rows'])==8
cases={}
for k,t in p['rows'].items():
 assert len(t)==114 and not t[0]['gone']
 death=next(i for i,r in enumerate(t) if r['gone'])
 pre,row=t[death-1],t[death]; hero=k.split('-',2)[2]
 port=[39819,39819]
 assert row['a']['hp']==0 and pre['a']['hp']>0 and row['b']['hp']==3000
 assert sum(([e[:3] for e in r['ev'] if e[0]=='death']==[['death',701,702]]) for r in t)==1
 assert sum(([e[:3] for e in r['ev'] if e[0]=='kill']==[['kill',702,701]]) for r in t)==1
 assert any(e[0]=='damaged' and e[1:3]==[701,702] for e in row['ev']), (k,row['ev'])
 assert all(not r['fallen'] and not r['graves'] and not r['corpse'] and any(q[0]==701 for q in r['bodies']) for r in t[:death]),k
 assert all(not r['corpse'] and not any(q[0]==701 or 'iskelet' in str(q[1]) for q in r['bodies']) for r in t[death:]),k
 assert all(r['portal']==port and r['a']['phase']==0 and r['b']['phase']==0 for r in t),k
 end=next(i for i in range(death+1,len(t)) if not t[i]['graves'])
 a=row['graves'][0]
 assert abs(a[3]-row['a']['x'])<1e-10 and a[:3]==[hero,row['a']['team'],1]
 for r in t[death:end]:
  assert len(r['fallen'])==len(r['graves'])==1 and r['fallen'][0][:3]==[True,hero,a[3]]
  assert r['graves'][0][:6]==a[:6]
 assert not any(r['graves'] or r['fallen'] for r in t[end:]),k
 assert math.isclose(t[end]['ts']-row['ts'],2.44,abs_tol=.05), (k,t[end]['ts'],row['ts'])
 cases[k]={'deathStep':death,'removedAtStep':end,'deathSec':row['ts']-10,'durationDisplayedToRemoval':t[end]['ts']-row['ts'],'grave':a,'lifeAtDeath':row['fallen'][0][3],'hpBeforeLethal':pre['a']['hp'],'events':row['ev'],'corpseFrames':sum(bool(r['corpse']) for r in t)}
print(json.dumps({'sha':p['sha'],'rows':8*114,'cases':cases},indent=2))
