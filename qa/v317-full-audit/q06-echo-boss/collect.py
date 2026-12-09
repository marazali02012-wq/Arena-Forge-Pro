from pathlib import Path
import json, math
old='b1c3643ca5db1d6d1568c8e49a3f48ea0e1c28f322098d2e02b8fc568509aeee'
scale='44779d23dadb7bb232a35547dc6a5c109ec1a2712f3f8d697817de936206e672'
new='824c48ecd167d017512ef5b58803db7b9d236a42f7ac1e5a08e5b4ca5d54dce5'
def read(folder,fn,sha,code=True):
    if code: assert Path(folder+'.exit').read_text().strip()=='0',folder
    d=json.loads(Path(folder,fn).read_text())
    assert d.get('sha',d.get('sha256'))==sha
    assert not d.get('errors')
    return d
info={'base':old,'candidate':new,'visual':[],'combat':[],'matches':[]}
for w in (740,800):
    ra=read(f'label-base-{w}','RESULT.json',old)
    rb=read(f'label-v2-{w}','RESULT.json',new)
    assert 'KIZIL ŞÖVALYE' in ra['words'] and 'KIZIL ŞÖVALYE' not in rb['words']
    assert 'AYNA CELLADI' in ra['words'] and 'AYNA CELLADI' in rb['words']
    a,b=ra['data'],rb['data']
    assert [u['px'] for u in a[1:]]==[u['px'] for u in b[1:]]
    assert abs(b[0]['px']/a[0]['px']-(1.60/1.32))<1e-6
    assert [{k:u[k] for k in ('x','hp','atk')} for u in a]==[{k:u[k] for k in ('x','hp','atk')} for u in b]
    info['visual'].append({'width':w,'base_px':a[0]['px'],'candidate_px':b[0]['px'],'neighbor_px':[u['px'] for u in a[1:]],'wrong_name_removed':True})
a=read('combat-base','results.json',old);b=read('combat-v2','results.json',new)
assert len(a['rows'])==len(b['rows'])==6
art={'walk','pose','frame','smallPaint'}
for x,y in zip(a['rows'],b['rows']):
    strip=lambda o:{k:v for k,v in o.items() if k not in ('poseSample','after')}
    mechanics=lambda o:{k:v for k,v in o.items() if k not in art}
    assert strip(x)==strip(y)
    assert mechanics(x.get('after',{}))==mechanics(y.get('after',{}))
    assert [mechanics(z) for z in x.get('poseSample',[])]==[mechanics(z) for z in y.get('poseSample',[])]
    info['combat'].append({'width':y['width'],'mode':y['start']['mode'],'unchanged':True})
for f,sha in [('base-740',old),('base-800',old),('candidate-800',scale),('final-wave/740',scale),('final-wave/v2-740',new)]:
    if not Path(f,'result.json').exists():continue
    data=read(f,'result.json',sha,False); r=data['rows'][0]; assert not r['errors']
    n=r.pop('boss'); r.pop('trace'); r.pop('ledger_before');r.pop('ledger_after')
    r['boss']={'samples':len(n),'first':n[0] if n else None,'min_hp':min((z['hp'] for z in n),default=None),
          'bigger_neighbors':sum(z['maxNear']>z['px'] for z in n),'peak_pulse':max((z['pulse'] for z in n),default=None)}
    info['matches'].append({'case':f,**r})
Path('SONUC.json').write_text(json.dumps(info,ensure_ascii=False,indent=1)+'\n')
