"""Ensure presentation improves without changing damage or position."""
import json, sys
from pathlib import Path
a,b=(json.loads((Path(p)/'results.json').read_text()) for p in sys.argv[1:])
assert len(a)==len(b)==5
for i,(old,new) in enumerate(zip(a,b)):
    assert all(old[k]==new[k] for k in ('type','team','lane','blocked','width','legacy'))
    assert old['hit']['damage']==new['hit']['damage']>0
    for x,y in zip(old['hit']['points'],new['hit']['points']):
        assert all(x[k]==y[k] for k in ('hp','x','flash')),(i,x,y)
    assert old['death']['first']['graves'][0]['x']==new['death']['first']['graves'][0]['x']
    assert old['expiry']==[0,0] and new['expiry']==[1,0]
    assert new['death']['pixels']['colored']>old['death']['pixels']['colored']
    assert len(new['death']['first']['frames'])==1
    old_rig=[p['hurt'] for p in old['hit']['points'] if p['hurt'] is not None]
    new_rig=[p['hurt'] for p in new['hit']['points'] if p['hurt'] is not None]
    if i<3:
        assert old_rig and new_rig and 0<max(new_rig)<max(old_rig)*.52
        assert sum(h>0 for h in new_rig)<sum(h>0 for h in old_rig)
    else:
        old_atlas=[p['atlas'] for p in old['hit']['points']]
        new_atlas=[p['atlas'] for p in new['hit']['points']]
        assert all(old_atlas) and all(new_atlas)
        assert 0<sum(p['state']=='hurt' for p in new_atlas)<sum(p['state']=='hurt' for p in old_atlas)
        assert max(p['frame'] for p in new_atlas if p['state']=='hurt')<=1
    print(new['type'], new['team'], old['death']['pixels']['colored'], '→', new['death']['pixels']['colored'])
