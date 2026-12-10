from pathlib import Path
import json,sys
p=json.loads((Path(sys.argv[1])/'trace.json').read_text())
assert p['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert len(p['rows'])==12
cases={}
def mech(r):
 return {k:r[k] for k in ('ts','combat','gameRng','portal','order','paths')}|{k:{n:r[k][n] for n in ('hp','x','hit','dir','phase','team','vis')} for k in ('a','b')}
for k,v in p['rows'].items():
 t=v['trace']; q=v['probes']
 assert len(t)==24 and all(r['passes']==1 and len(r['alpha'])==2 for r in t), k
 assert all(r['alpha'][0][:2]!=r['alpha'][1][:2] for r in t),k
 assert [len(q[m]['alpha']) for m in ('stock','without','duplicate')]==[2,0,4],k
 assert mech(q['stock'])==mech(q['without'])==mech(q['duplicate'])==mech(t[-1]),k
 assert abs(t[-1]['a']['x']-t[0]['a']['x'])>.015 and abs(t[-1]['b']['x']-t[0]['b']['x'])>.015,k
 cases[k]={'twoShadowsPerTick':len(t),'positiveNegativeDraws':[2,0,4],'start':t[0]['alpha'],'end':t[-1]['alpha'],'paths':q['stock']['paths']}
print(json.dumps({'sha':p['sha'],'ticks':24*12,'controlledDraws':3*12,'cases':cases},indent=2))
