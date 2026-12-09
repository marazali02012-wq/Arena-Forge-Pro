"""Regressions for the exact assembled candidate (Chromium and controlled battle fixtures)."""
from pathlib import Path
import json
from hashlib import sha256
sha=sha256(Path('candidate.html').read_bytes()).hexdigest()
assert sha=='488f27a7c6956699b9785b4e1b90e04a7076f62c101736207859954965336602'
def load(p):
    return json.loads(Path(p).read_text())
def passed(s):
    assert Path(s+'.exit').read_text().strip()=='0',s

out={'sha256':sha,'replay':[],'hit_cases':0,'boss_cases':0,'visual_walk_blend_differences':[]}
for w in (740,800):
    passed(f'hit-{w}')
    h=load(f'hit-{w}/result.json')
    solo=load(f'../q06-hit-truth/green-{w}/result.json')
    assert h['sha256']==sha and not h['errors'] and len(h['rows'])==12
    assert h['rows']==solo['rows']
    out['hit_cases']+=len(h['rows'])
    passed(f'replay-{w}')
    m=load(f'replay-{w}/result.json')
    assert m['sha256']==sha and len(m['rows'])==1
    m=m['rows'][0]
    assert not m['errors'] and len(m['results'])==1
    assert m['before']['floor']==1 and m['after']['floor']==2
    assert m['afterReplay']==m['after'] and m['after']['credits']-m['before']['credits']==244
    assert m['after']['cups']==m['before']['cups']
    a,b=m['replay']
    assert a['pool']['ready']>0 and b['pool']['bytes']==b['pool']['ready']==0
    out['replay'].append({'width':w,'drags':m['drags'],'result':m['results'][0],
        'bytes_before':a['pool']['bytes'],'bytes_after':b['pool']['bytes'],'once_profile':m['afterReplay']})

passed('boss')
before=load('../q06-boss-contact/v2-after/results.json')
after=load('boss/results.json')
assert after['sha']==sha and not before['errors'] and not after['errors']
assert len(before['rows'])==len(after['rows'])==18
strip=lambda o:{k:v for k,v in o.items() if k not in ('poseSample','after')}
state=lambda o:{k:v for k,v in o.items() if k not in ('smallPaint','shift','walk')}
out['boss_visual_peaks']=[]
for a,b in zip(before['rows'],after['rows']):
    key=(b['width'],b['start']['mode'])
    assert strip(a)==strip(b),key
    assert state(a.get('after',{}))==state(b.get('after',{})),key
    x,y=a.get('poseSample',[]),b.get('poseSample',[])
    assert list(map(state,x))==list(map(state,y)),key
    peak=max([0]+[abs(q['shift']) for q in y])
    assert peak<=8.64,key
    out['boss_visual_peaks'].append([*key,round(peak,3)])
    diffs=sum(p.get('walk')!=q.get('walk') for p,q in zip(x,y))
    if diffs:out['visual_walk_blend_differences'].append([*key,diffs])
    out['boss_cases']+=1
Path('SONUC.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(out,ensure_ascii=False))
