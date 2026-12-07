"""Reproduce shared rigid-body fallback and validate the isolated spear prototype."""
import json
import math
import sys
from pathlib import Path
def results(tag):
    return json.loads((Path(sys.argv[1])/('heroic-'+tag)/'result.json').read_text())
prev=results('spear-before')
candidate=results('arm-verify')
hand=results('arm-hand')
baseline=results('arm-current-2d')
old2d,oldGL,newGL=(results(x) for x in ('arm-old-2d','arm-old-gl','arm-new-gl'))
assert len(prev['cases'])==len(candidate['cases'])==6
assert candidate['hash']==hand['hash']=='283cd7a6f78086f35f90f91b1a658ed34ae29789a4039ff1db6ebb86e5198adc'
focus=[]
for a,b in zip(prev['cases'],candidate['cases']):
    assert all(a[k]==b[k] for k in ('type','team','lane','setup','hits','min'))
    assert all(all(x[k]==y[k] for k in ('x','dist','eng','hits','aHp','bHp','errors')) for x,y in zip(a['trace'],b['trace']))
    steps=[f for f in b['trace'] if f['move']>.08 and f.get('cut')]
    assert len(steps)>0
    focus.append(dict(team=b['team'],lane=b['lane'],steps=len(steps),hits=b['hits']))
rigid=[]
for data,n in ((old2d,2),(baseline,14),(oldGL,2),(newGL,2)):
    assert len(data['cases'])==n and not data['errors']
    gl=data in (oldGL,newGL)
    for c in data['cases']:
        ts=c['trace']
        assert all(x['mode']==('gl' if gl else '2d') and not x['drawErrors'] for x in ts)
        assert c['hits']>0 and any(x['tau'] is not None for x in ts)
        if not gl:
            gp=[x['grip'] for x in ts if x.get('grip')]
            assert gp and not any(x['layer'] for x in gp)
            assert any(math.hypot(x['dx'],x['dy'])>.3 for x in gp)
    rigid.append({'sha':data['hash'],'renderer':'gl' if gl else '2d','cases':n})
grip={}
for c in hand['cases']:
    strikes=[f for f in c['trace'] if f['tau']==0 and f['grip'].get('actualHand') and f['grip'].get('bodyHand')]
    assert strikes
    shifts=[round(math.dist(f['grip']['actualHand'],f['grip']['bodyHand']),2) for f in strikes]
    assert min(shifts)>5
    for f in strikes:
        a,body=f['grip']['actualHand'],f['grip']['bodyHand']
        assert (a[0]-body[0])*(1 if c['team']=='ally' else -1)>0
    grip[c['team']]=shifts
full={}
for mode in ('arena','tower'):
    d=json.loads((Path(sys.argv[1])/'arm-full'/'51150'/f'{mode}.json').read_text())
    assert d['sha']==candidate['hash'] and len(d['tally'])==1 and not d['errors'] and not d['summary']['errors'] and not d['summary']['playing']
    full[mode]={'terminal':True,'won':d['tally'][0]['result']}
print(json.dumps(dict(focus=focus, comparison=rigid,strike_hand_offset_device_px=grip,matches=full),indent=2))
