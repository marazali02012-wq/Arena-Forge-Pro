from pathlib import Path
import json,math
from PIL import Image

def load(name):
    assert Path(name+'.exit').read_text().strip()=='0',name
    x=json.loads(Path(name,'results.json').read_text())
    assert len(x['rows'])==2 and not x['errors'],name
    return x

def equivalent(x,y):
    if isinstance(x,dict):
        return x.keys()==y.keys() and all(equivalent(v,y[k]) for k,v in x.items())
    if isinstance(x,list):
        return len(x)==len(y) and all(equivalent(p,q) for p,q in zip(x,y))
    if type(x) in (int,float) and type(y) in (int,float):
        return math.isclose(x,y,abs_tol=1e-6)
    return x==y

a=load('exact-before')
b=load('exact-after')
assert a['sha']=='488f27a7c6956699b9785b4e1b90e04a7076f62c101736207859954965336602'
assert b['sha']=='20e1bcb2b4b2e7e9a191c13aef448f7c58c368c78b5d119831f4029ab2b19fc3'
rows=[]
for x,y in zip(a['rows'],b['rows']):
    for k in ('width','start','ev'):
        assert equivalent(x[k],y[k]),(k,x[k],y[k])
    keep=lambda v:{k:z for k,z in v.items() if k not in ('walk','pose','frame')}
    for k in ('at','after'):
        assert equivalent(keep(x[k]),keep(y[k])),(k,x[k],y[k])
    at=y['ev'][0]['t']
    m=[q for q in y['hitPaint'] if abs(q['t']-at)<.001]
    assert not x['paint'] and len(m)==3 and len({(q['x'],q['y']) for q in m})==3,(x,y)
    assert all(q['frame']==2 for q in m) and len(y['paint'])>len(m)
    rows.append({'width':y['width'],'hits':y['ev'],'visual_at_impact':m,'before_at_impact':0,'total_draws_through_tick_8':len(y['paint']),'mechanics_equal':True})
out={'base':a['sha'],'candidate':b['sha'],'rows':rows}
if Path('natural/740/result.json').exists():
    r=json.loads(Path('natural/740/result.json').read_text())
    assert r['sha256']==b['sha']
    m=r['rows'][0]; m.pop('trace')
    out['natural_740']={'exit':int(Path('natural.exit').read_text()),**m}
Path('SONUC.json').write_text(json.dumps(out,indent=1,ensure_ascii=False)+'\n')

sheet=Image.new('RGB',(720,320))
for i,w in enumerate((740,800)):
    for j,name in enumerate(('exact-before','exact-after')):
        src=Image.open(f'{name}/{w}-hit.png')
        c=src.crop((int(w*.43),38,int(w*.43)+360,198))
        sheet.paste(c,(j*360,i*160))
sheet.save('ISABET.webp',quality=74)
