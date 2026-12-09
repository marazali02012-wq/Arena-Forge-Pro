from pathlib import Path
import json
rows=[]
sha='488f27a7c6956699b9785b4e1b90e04a7076f62c101736207859954965336602'
for w in (740,800):
    root=f'sky-{w}'
    assert Path(root+'.exit').read_text().strip()=='0'
    out=json.loads(Path(root,'result.json').read_text())
    assert out['sha256']==sha
    r=out['rows'][0]
    del r['trace']
    q=r['observed']
    assert q['name']=='Fırtına Ejderi' and q['spawn']==1
    assert q['maxWalk']>.025 and q['normalBoss']>0 and q['normalAlly']>0
    assert q['marks'] and all(x['loss']>0 for x in q['marks'])
    assert q['shift']<=8.64 and r['after']['cups']==r['before']['cups']
    assert r['results'][0]['v']=='loss' and r['after']['floor']==r['before']['floor']==5
    assert r['after']['credits']-r['before']['credits']==r['results'][0]['gain']['credits']==40
    rows.append(r)
Path('SONUC.json').write_text(json.dumps({'sha256':sha,'rows':rows},ensure_ascii=False,indent=1)+'\n')
