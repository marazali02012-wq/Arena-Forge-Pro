from pathlib import Path
import hashlib,json,sys
a,b,f,p,q=map(lambda r:Path(r)/'results.json',sys.argv[1:])
def load(x):return json.loads(x.read_text())
left,right,fail=map(load,(a,b,f))
assert len(left)==len(right)==10 and len(fail)==1 and left[0]==fail[0]
assert p.read_bytes()==q.read_bytes()
entry=load(p);assert len(entry)==6
out=[]
for x,y in zip(left,right):
 def record(k):return {**k,'trace':[{**z,'paints':[a for a in z['paints'] if a['type']!='cut3d']} for z in k['trace']]}
 assert x==record(y),(x['label'],next((i for i,(l,r) in enumerate(zip(x['trace'],record(y)['trace'])) if l!=r),None))
 assert len(x['trace'])==50
 prog=[]
 for z in y['trace']:
  cuts=[o for o in z['paints'] if o['type']=='cut3d'];assert len(cuts)<=1
  if cuts:
   assert len(z['hits'])==1 and 0<=z['t']-z['hits'][0]['t']<.3+1e-7
   p0=cuts[0];assert p0['flip']==(1 if y['team']=='ally' else -1)
   prog.append(p0['a'][0]//88)
 if x['mode'] in ('soft','hard'):assert prog==list(range(8)),(x['label'],prog)
 else:assert not prog
 out.append({'case':x['label'],'trace':len(x['trace']),'targetDamage':x['init']['target']['hp']-x['trace'][-1]['target']['hp'],'frames':prog,
      'shadowXDraws':sum(sum(o['type']=='shadow-X' for o in row['paints']) for row in x['trace'])})
rows=[]
for v in entry:
 t=v['trace']; before=[z for z in t if z['hidden']]
 hps=[next((u[4] for u in z['units'] if u[1]=='af37_kilicli_asker'),None) for z in t]
 hpsteps=[hps[i-1]-hps[i] for i in range(1,len(t)) if hps[i-1] and hps[i] and hps[i]<hps[i-1]]
 rows.append({'case':v['kind'],'team':v['team'],'hidden':len(before),'damages':hpsteps,'ticks':len(t),'graveAtMost':max(len(z['fallen']) for z in t)})
print(json.dumps({'special_and_basic':out,'pairedTicks':500,'corruptExactTicks':50,'entry_exact':rows,'entry_exact_sha256':hashlib.sha256(p.read_bytes()).hexdigest()},indent=2))
