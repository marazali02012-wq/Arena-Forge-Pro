from pathlib import Path
import json,sys,collections
p=json.loads((Path(sys.argv[1])/'trace.json').read_text())
assert p['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert set(p['rows'])=={'740-ally-1','800-ally-1'}
out={}
for k,t in p['rows'].items():
 assert len(t)==112 and all(r['bounds'] and r['portal']==[39819,39819] for r in t),k
 phase=collections.Counter(r['phase'] for r in t)
 assert set(phase)=={0,1,2,3}
 assert len({r['bounds']['px'] for r in t})==1
 hits=[]
 scale={}
 phases=collections.defaultdict(list)
 for i,r in enumerate(t):
  d=r['bounds'];assert abs(d['groundDelta'])<1e-5 and abs(d['footGap'])<1.7,k
  assert d['ops'] and len(d['ops'])==len(d['dst'])
  for o,z in zip(d['ops'],d['dst']):
   cell=o[2]
   scale.setdefault(cell,set()).add(round(z[0]*z[2]/cell,8))
  for hit in r['log']:
   assert i>0 and t[i-1]['enemyHp']-r['enemyHp']==hit[1]
   assert d['ops'][0][2]==144
   hits.append((i,hit[1],hit[2],r['ax'],r['bx']))
  name=f'special-{r["phase"]}' if r['phase'] else 'normal-atlas' if d['ops'][0][2]==144 else 'idle' if i<8 else 'walk-or-idle'
  phases[name].append(d)
 assert set(scale)=={144,256} and all(len(v)==1 for v in scale.values()),(k,scale)
 assert [h[1:3] for h in hits]==[(14,'hit'),(13,'af285Physical')],(k,hits)
 assert any(r['walk']>.4 for r in t) and all(not r['walk'] for r in t[:8])
 metrics={name:{key:[min(b[key] for b in a),max(b[key] for b in a)] for key in ('h','w','coreH','coreW','peripheralAlphaPx','footGap')} for name,a in phases.items()}
 out[k]={'ticks':len(t),'phaseTicks':dict(phase),'hitEvents':hits,'drawScaleBySourceCell':{x:list(v) for x,v in scale.items()},'normScale':t[0]['bounds']['px'],'alpha':metrics,'largestCrouchTrace':[(i,t[i]['bounds']['h'],t[i]['bounds']['footGap'],t[i]['bounds']['ops']) for i in [46,47,49,50,51,52]]}
print(json.dumps({'sha':p['sha'],'results':out},indent=2))
