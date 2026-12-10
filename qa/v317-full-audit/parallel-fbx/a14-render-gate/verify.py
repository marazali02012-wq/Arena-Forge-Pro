import json,math,sys
from pathlib import Path

j=json.loads((Path(sys.argv[1])/'trace.json').read_bytes())
assert j['sha']==sys.argv[2] and len(j['rows'])==84
stats={}
for key, rows in j['rows'].items():
    width,team,lane,*suffix=key.split('-');case='-'.join(suffix);lane=int(lane)
    assert len(rows)==165
    assert all(r['portal']==[39819,39819] and not r['err'] for r in rows),key
    assert all(all(p['hp']==1000 and p['absorb']==0 for p in r['players'][2:]) for r in rows),key
    assert all(r['players'][0]['hp']==1000 for r in rows),key
    changes=[r for i,r in enumerate(rows) if r['calls'] and (i==0 or not rows[i-1]['calls'])]
    samples=[s for r in rows for s in r['samples']]
    grips=[s for s in samples if s['grip']]
    assert samples and all(s['actualRig']=='af37_iskelet_kalkanli' and s['mode']=='2d' and s['k']>0 for s in samples),key
    if case in ('positive','normal'):assert grips,key
    if case=='positive':
        assert len(rows[-1]['calls'])==len(changes)==1,key
        t,a,life,uid=rows[-1]['calls'][0];s=changes[0]['players'][0]
        assert a==220 and life==2.8 and uid==741 and s['absorb']==220 and abs(s['until']-t-2.8)<1e-8,key
        assert rows[-1]['t']>s['until'] and not rows[-1]['players'][0]['absorb'],key
        p,=rows[-1]['damage']
        assert p['before']['absorb']==220 and p['after']['absorb']<220 and p['dealt']==0 and p['after']['hp']==p['before']['hp']==1000,key
    elif case!='late-depart':
        assert not changes and not rows[-1]['calls'] and all(not r['players'][0]['absorb'] for r in rows),key
    if case=='normal':
        assert all(not r['phase'] for r in rows) and any(r['winding'] for r in rows),key
        assert rows[-1]['players'][0]['hits']>0 and rows[-1]['players'][1]['hp']<1000,key
    else:
        assert all(r['players'][1]['hp']==1000 and not r['players'][0]['hits'] for r in rows),key
    if case in ('cut','depart'): assert any(r['phase']==1 for r in rows) and not any(r['phase']==2 for r in rows),key
    if case in ('boundary','rear'): assert all(not r['phase'] for r in rows),key
    if case=='late-depart':assert any(r['phase']==2 and r['players'][1]['lane']!=lane for r in rows),key
    stats[key]={'grip_frames':len(grips),'runtime_pose_frames':len(samples),'flip_signs':sorted({s['flip'] for s in samples}),
    'max_shield_pivot_proxy_css':max(math.dist(s['armR'],s['shieldPivot']) for s in samples),
    'max_sword_pivot_proxy_css':max(math.dist(s['armL'],s['swordPivot']) for s in samples),
    'receipts':len(rows[-1]['calls']),'late_cast_policy_observation_only':case=='late-depart'}
for width in (740,800):
    for lane in range(3):
        for case in ('positive','normal'):
            l=stats[f'{width}-ally-{lane}-{case}']['flip_signs']
            r=stats[f'{width}-enemy-{lane}-{case}']['flip_signs']
            assert len(l)==len(r)==1 and l[0]==-r[0],(width,lane,case)
print(json.dumps({'sha':j['sha'],'cases':len(stats),'simulation_ticks':sum(map(len,j['rows'].values())),'stats':stats},indent=2))
