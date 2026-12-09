from pathlib import Path
import hashlib,json,sys
D=Path(__file__).parent
pack=json.loads((D/'pack.json').read_text())
a,b=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
assert len(a['runs'])==len(b['runs'])==2
assert a['sha']=='d5e826e145796714862e0394daa26ca689d5ac7ef312982ac590869685f4be52'
out={'base':a['sha'],'candidate':b['sha'],'new':7,'total_with_body_or_weapon_motion':48,'tests':[]}
for x,y in zip(a['runs'],b['runs']):
 assert (x['w'],x['team'])==(y['w'],y['team']) and not (x['errors'] or y['errors'])
 assert set(x['visual'])==set(y['visual']) and len(y['visual'])==59
 modes=('normal','release','special','cast')
 assert not any(r[m]['paint'] for r in x['visual'].values() for m in modes)
 assert set(pack)=={k for k,r in y['visual'].items() if any(r[m]['paint'] for m in modes)}
 assert all(not r[m]['paint'] for r in y['visual'].values() for m in ('idle','stunned'))
 cards={}
 for k,z in y['real'].items():
  old=x['real'][k]
  assert len(old)==len(z)==100
  trim=lambda r: {k:v for k,v in r.items() if k!='paint'}
  assert all(trim(l)==trim(r) for l,r in zip(old,z)),(y['w'],k)
  cards[k]={'hp_loss':3000-z[-1]['h'],'hits':z[-1]['hit'],'special_steps':sum(bool(r['phase']) for r in z),'visual_steps':sum(r['paint'] for r in z)}
  assert cards[k]['hp_loss']>0 or cards[k]['special_steps']>0,(k,cards[k])
  assert cards[k]['visual_steps']>0,(k,cards[k])
  if k=='afn_kehribar_sovalye': assert any((t['cover'] or 0)>0 for t in z)
 out['tests'].append({'width':y['w'],'team':y['team'],'visual_cards':list(pack),'paired_engine_ticks':700,'cards':cards})
print(json.dumps(out,ensure_ascii=False,indent=2))
