from pathlib import Path
import json
out={'baseline':'20e1bcb2b4b2e7e9a191c13aef448f7c58c368c78b5d119831f4029ab2b19fc3','candidate':'b1c3643ca5db1d6d1568c8e49a3f48ea0e1c28f322098d2e02b8fc568509aeee','screens':[]}
key='afp263:boss_bosluk_imparatoru'
def load(n,sha,s):
    assert Path(n+'.exit').read_text().strip()=='0'
    d=json.loads(Path(n,'RESULT.json').read_text())
    assert not d['errors'] and d['sha']==sha and len(d['rows'])==s
    return d
for w in (740,800):
    a=load(str(w),out['baseline'],14); b=load(f'all-fixed-{w}',out['candidate'],14)
    assert [r['key'] for r in a['rows']]==[r['key'] for r in b['rows']]
    l=[]
    for x,y in zip(a['rows'],b['rows']):
        k=y['key']
        assert isinstance(y['visual']['x'],(float,int)) and y['attack']['type']
        if k==key:
            assert x['ready'] and y['ready'] and x['pose']['type']=='hero-mesh'
            assert y['pose']['type']==y['attack']['type']=='atlas'
            assert y['visual']['px']>x['visual']['px']
        else:
            assert x['pose']['type']==y['pose']['type'] and x['attack']['type']==y['attack']['type'],k
            assert x['visual']['px']==y['visual']['px'],k
        l.append({'key':k,'before':x['pose']['type'],'after':y['pose']['type'],'attack':y['attack']['type'],'body_px':round(y['visual']['px'],2)})
    out['screens'].append({'width':w,'bosses':l})
if Path('dark-natural/740/result.json').exists():
    d=json.loads(Path('dark-natural/740/result.json').read_text())
    assert d['sha256']==out['candidate']
    r=d['rows'][0];raw=r.pop('imperator')
    out['natural']={'exit':int(Path('dark-natural/run.exit').read_text()),'frames':len(raw),'first':raw[0] if raw else None,'paths':sorted({str(z['type']) for z in raw}),**r}
Path('SONUC.json').write_text(json.dumps(out,ensure_ascii=False,indent=1)+'\n')
