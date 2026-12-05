from pathlib import Path
from collections import Counter
import json,math
root=Path('/tmp');report={}
for kind in ['full','lite','stun','normal']:
    def get(k):return json.loads((root/f'm18-{k}-{kind}'/'results.json').read_text())
    a,b=get('base'),get('final')
    assert [x['label'] for x in a]==[x['label'] for x in b]
    assert len(a)==(8 if kind in ('full','normal') else 6)
    c=Counter()
    for x,y in zip(a,b):
        assert x['init']['x']==y['init']['x'] and x['init']['atk']==y['init']['atk'] and x['init']['period']==y['init']['period']
        assert x['errors']==y['errors']==[] and len(x['trace'])==len(y['trace'])
        for old,new in zip(x['trace'],y['trace']):
            for k in ('byId','hp','normal','hits','events','absorb','t','x','p','prog','until','lane','errors'):
                assert old[k]==new[k],(kind,y['label'],k,old[k],new[k])
            assert old['meshes']==0
            if kind in ('lite','stun'):assert new['meshes']==0
            if kind=='lite':assert new['pose'] is None
            c['frames']+=1;c['mesh_frames']+=bool(new['meshes']);c['pose_frames']+=bool(new['pose'])
            c['max_prisms']=max(c['max_prisms'],new['meshes'])
            c['old_title_clashes']+=bool(old['overlap'] or old['titleClash'])
            c['new_title_clashes']+=bool(new['overlap'] or new['titleClash'])
        end=y['trace'][-1]
        if kind=='full':
            assert end['events']==[{'id':end['events'][0]['id'],'k':'frost_ridge','t':end['events'][0]['t'],'x0':end['x'],'x1':end['x']+y['init']['dir']*.15,'life':.69}]
            h=end['hits'][0]['t'];q=next(z for z in y['trace'] if z['hits'])
            for uid,xx,hp,slow,delay,slow_until,gate in q['byId']:
                expected=uid in (2,3,5)
                assert math.isclose(slow,1.2 if expected else 0) and math.isclose(delay,h+2 if expected else 0) and math.isclose(slow_until,h+1.8 if expected else 0)
            assert sum(z['meshes']>0 for z in y['trace'])>=8
        if kind=='normal':assert any(z['meshes']>=2 for z in y['trace'])
        c['hits']+=len(end['hits']);c['normal_hits']+=len(end['normal']);c['cases']+=1
    report[kind]=dict(c)
Path('results-proof.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False))
