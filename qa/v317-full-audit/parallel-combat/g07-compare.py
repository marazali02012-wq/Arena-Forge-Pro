from pathlib import Path
import json,sys
P=[json.loads((Path(d)/'trace.json').read_text()) for d in sys.argv[1:]]
assert [len(x['rows']) for x in P]==[4,4]
assert P[0]['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert P[1]['sha']=='d42ea2bea6b5dd7fb89d1d5d45f06c26b1ce6dc722fe0909308c51d8363335bf'
def mech(row):
 return {k:row[k] for k in ('ts','portal','gameRng')}|{s:{k:row[s][k] for k in ('hp','x','hit','hitAt','stun','dir','phase','team','cd','period','eng')} for s in ('a','b')}
def pause(t):
 return next(i for i,v in enumerate(t) if i>8 and v['a']['x']==t[i-1]['a']['x'] and t[i-1]['a']['walk']>.45)
def planted(rows):
 s=[x['a']['feet'] for x in rows]
 level=[max(v[j][1] for v in s[-3:]) for j in (0,1)]
 on=lambda v,j:v[j][1]>=level[j]-.8
 lifts=[sum(not on(v,j) for v in s) for j in (0,1)]
 delta=sum(abs(v[j][0]-u[j][0]) for u,v in zip(s,s[1:]) for j in (0,1) if on(v,j) and on(u,j))
 return {'groundedDriftCSS':delta,'footLiftCounts':lifts,'framesBothLifted':sum(not any(on(v,j) for j in (0,1)) for v in s)}
res={}
for w in (740,800):
 a,b=[p['rows'][f'{w}-walk'] for p in P]
 c,d=[p['rows'][f'{w}-fight'] for p in P]
 assert len(a)==len(b) and len(c)==len(d)==114 and all(mech(x)==mech(y) for T,U in ((a,b),(c,d)) for x,y in zip(T,U)),w
 i=pause(a);j=pause(c)
 assert i==pause(b) and j==pause(d)
 assert len(a[i:])==14 and all(x['a']['x']==a[i]['a']['x'] and not x['a']['hit'] and not x['a']['phase'] for x in a[i:])
 sta,old=planted(a[i:]),planted(b[i:])
 assert sta['framesBothLifted']==0 and sta['groundedDriftCSS']<old['groundedDriftCSS'],(w,sta,old)
 assert all(x['a']['phase']==0 and x['b']['phase']==0 for x in c)
 normal=[(k,x['ts'],x['a']['hit'],x['a']['lunge']) for k,x in enumerate(c) if k>j and x['a']['hit']>c[k-1]['a']['hit']]
 assert normal and any(c[n]['b']['hp']<c[n-1]['b']['hp'] for n,*_ in normal)
 first=c[j:j+14]; points=[r['a']['feet'] for r in first]; supportMin=[min(abs(v[f][0]-u[f][0]) for f in (0,1)) for u,v in zip(points,points[1:])]
 assert max(supportMin)<.1,(w,supportMin)
 res[w]={'pauseStep':i,'fightPauseStep':j,'breakout':sta,'historicGateOff':old,'normalContacts':normal,'firstContactWindowMaxSmallestStepDisplacement':max(supportMin),'firstContactWindowMaxLungeRig':max(r['a']['lunge'] for r in first),'pairedRows':len(a)+len(c)}
print(json.dumps({'sha':[x['sha'] for x in P],'cases':res},indent=2))
