"""Verify the two natural match pairs and exact scene lifecycle without hiding skipped natural triggers."""
import hashlib,json
from pathlib import Path
root=Path('.')
sha=(root/'sha.txt').read_text().strip()
base='0ba71ffa9a4f31bfff3432a232a51a794c920d8c2d21fc9e3250d6ee68693faa'
def read(p):return json.loads(p.read_text())
def code(p):return int(p.read_text())
control=[]
for name in ('base-800','new-800','new-740'):
 d=root/name; r=read(d/'result.json'); before=name=='base-800'
 assert r['sha256']==(base if before else sha)
 assert not r['errors'] and len(r['frames'])==3
 assert all(v['drawn'] and v['sourceUnchanged'] for v in r['frames'])
 assert r['first']==r['warm']==r['warm_used']==r['active_after_timer']
 assert r['first']['ready'] and r['cold']['ready']
 ec=code(root/f'controlled-{name}.exit')
 r.update(test=name,exit=ec,cast3_sha256=hashlib.sha256((d/'cast-3.png').read_bytes()).hexdigest())
 if before:
  assert ec==1 and r['at_idle'] is not None and r['cold']['id']==r['first']['id']
  assert 'AssertionError: inactive menu retains ability graphics' in (root/f'controlled-{name}.log').read_text()
 else:
  assert ec==0 and r['at_idle'] is None and r['cold_before'] is None and r['cold']['id']!=r['first']['id']
 control.append(r)
natural=[]
for w in (800,740):
 p=root/f'fixed-{w}'; r=read(p/'menu.json'); a=read(p/'observed-fx.json')
 assert r['sha256']==sha and not r['errors']
 assert [m['result']['v'] for m in r['rows']]==['win','win']
 assert all(m['after']['floor']==m['before']['floor']+1 and m['drags']>0 for m in r['rows'])
 assert len(a['before'])>=2 and not a['after'] and any(v['draws']>0 for v in a['before'])
 assert {v['index'] for v in r['rows'][0]['end']['ability_sheets']} <= {v['index'] for v in r['rows'][1]['begin']['ability_sheets']}
 gate=(p/'fx-result.json')
 n=read(gate) if gate.exists() else {}
 ec=code(root/f'fixed-{w}.exit')
 natural.append(dict(width=w,matches=['win','win'],rapid_repeat_retained=len(r['rows'][1]['begin']['ability_sheets']),
          retained_on_menu=len(a['before']),drawn_before=sum(v['draws']>0 for v in a['before']),retained_after_13s=len(a['after']),emitted_before_idle=len(a['warm_first']),
          missed_before_idle=sum(not v['frame_drawn'] for v in a['warm_first']),cold_events=n.get('cold_first',[]),full_natural_plus_cold_exit=ec))
(root/'SONUC.json').write_text(json.dumps(dict(natural=natural,controlled=control),ensure_ascii=False,indent=2)+'\n')
print(json.dumps(natural,ensure_ascii=False,indent=2))
