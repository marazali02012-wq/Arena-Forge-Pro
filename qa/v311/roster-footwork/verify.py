"""Check painted leg strips from the actual Canvas calls and freeze combat outcome."""
import collections
import json
import sys
from pathlib import Path
def read(p):
    return json.loads(Path(p).read_text())
a,b,control=map(read,sys.argv[1:4])
assert a['hash']==control['hash']=='29913518e767971aac2cd970ca77d316e86f999c03823154ddac0ec177436bc1'
assert b['hash']=='7dbc46e624f2679d2625007485e4a3facb095cb3710f0915562257cdf1c6dae0'
assert a['errors']==b['errors']==control['errors']==[]
assert len(a['cases'])==len(b['cases'])==24
assert len(control['cases'])==36
rows=collections.defaultdict(lambda:dict(cases=0,walking_frames=0,before_steps=0,after_steps=0))
aliases={}
for case in control['cases']:
    tag=case['type']
    if tag in ['af37_mizrak_ustasi','af37_isik_okcusu']:
        data=[f['info']['name'] for f in case['trace'] if f.get('info')]
        expected='stormcaller' if case['team']=='ally' else 'flameguard'
        assert data and set(data)=={expected}
        aliases.setdefault(tag,{})[case['team']]=expected
for x,y in zip(a['cases'],b['cases']):
    assert all(x[k]==y[k] for k in ('type','team','lane','setup','hits','min'))
    assert x['hits']>0
    d=rows[x['type']]
    d['cases']+=1
    for i,j in zip(x['trace'],y['trace']):
        assert all(i[k]==j[k] for k in ('x','dist','eng','move','aHp','bHp','hits','windup'))
        if j.get('cut'):
            assert not j['eng'] and not j['stunned'] and j['info']['name']==x['type']
        if i['move']>.08 and i['cut'] is not None:
            d['walking_frames']+=1
            d['before_steps']+=bool(i['cut'])
            d['after_steps']+=bool(j['cut'])
assert len(rows)==4 and all(x['cases']==6 and x['before_steps']==0 and x['after_steps']>=.85*x['walking_frames'] for x in rows.values())
matches={}
if len(sys.argv)>4:
    for mode in ['tower','arena','echo']:
        r=read(Path(sys.argv[4])/f'{mode}.json')
        assert r['sha']==b['hash'] and len(r['tally'])==1 and not r['errors'] and not r['summary']['errors'] and not r['summary']['playing'],mode
        matches[mode]={'completed':True,'won':r['tally'][0]['result'],'t':r['summary']['time']}
print(json.dumps(dict(cases=rows,excluded_shared_rig=aliases,matches=matches),indent=2))
