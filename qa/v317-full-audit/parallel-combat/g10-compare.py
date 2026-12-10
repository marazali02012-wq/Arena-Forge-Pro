from pathlib import Path
import json,sys
p=[json.loads((Path(x)/'trace.json').read_text()) for x in sys.argv[1:]]
assert [len(x['rows']) for x in p]==[12,4,4,4]
assert p[0]['sha']==p[1]['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert p[2]['sha']==p[3]['sha']=='a9590f7dff83c01d7ef67876820afbe652d9509261f148c331efb19167dfe779'
cases={}; mech=lambda r:tuple(r[k] for k in ('ts','state','portal','fallen','gameRng'))
for w in (740,800):
 for team in ('ally','enemy'):
  k=f'{w}-{team}'
  s,m,d=[p[0]['rows'][k+'-'+q] for q in ('stock','muted','lethal')]
  b,c=[v['rows'][k+'-stock'] for v in p[1:3]]
  assert all(len(r)==80 for r in (s,m,d,b,c))
  assert all(mech(x)==mech(y)==mech(z)==mech(q) for x,y,z,q in zip(s,m,b,c)),k
  g=[(i,z) for i,r in enumerate(b) for z in r['gold']];h=[(i,z) for i,r in enumerate(c) for z in r['gold']]
  assert g and len(g)==len(h),k
  for (i,x),(j,y) in zip(g,h):
   assert i==j and all(x[c]==y[c] for c in ('phase','x','y','r')) and x['alpha']==1
   assert 0<y['alpha']<=.43 and abs(y['alpha']-.43*(1-y['phase']/.35))<1e-9
  dome=[[i,z['a']] for i,r in enumerate(b) for z in r['draws'] if z['active'][:2]==['dome',701]]
  dome_c=[[i,z['a']] for i,r in enumerate(c) for z in r['draws'] if z['active'][:2]==['dome',701]]
  assert dome and dome==dome_c and set(a for _,a in dome)=={.43},(k,dome[:6])
  n=next(i for i,r in enumerate(b) if r['state'][0][1]>0)
  assert b[n]['state'][0][0]>b[n-1]['state'][0][0] and any(x['state'][0][1]<b[n]['state'][0][1] for x in b[n+1:]),k
  dead=next(i for i,r in enumerate(d) if r['state'][0][0]==0)
  assert ['af37_agir_zirhli',True] in d[dead]['fallen']
  deathfx=[(i,x) for i,r in enumerate(d) for x in r['draws'] if i>=dead]
  assert deathfx and all(x['active'][:3]==['power','af37_agir_zirhli','result'] for _,x in deathfx)
  tested=p[3]['rows'][k+'-lethal']
  assert len(tested)==80 and all(mech(x)==mech(y) and x['draws']==y['draws'] for x,y in zip(d,tested)),k
  cases[k]={'grantStep':n,'grantAbsorb':b[n]['state'][0][1],'endAbsorb':b[-1]['state'][0][1],'hpBeforeGrant':b[n-1]['state'][0][0],'hpAfterGrant':b[n]['state'][0][0],'glowBefore':g,'glowAfter':h,'domeAlpha':.43,'deathStep':dead,'postDeathPassiveLastStep':max(i for i,_ in deathfx),'postDeathPassiveAgeMax':max(x['active'][3] for _,x in deathfx)}
print(json.dumps({'shaV320':p[1]['sha'],'shaCandidate':p[2]['sha'],'pairedRows':320,'lethalPairedRows':320,'cases':cases},indent=2))
