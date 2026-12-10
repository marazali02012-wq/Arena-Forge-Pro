#!/usr/bin/env python3
"""Compare the already-public V310 battle trace before and after HP observer.
Exact old input only; a traced fixture is not Phase28, online, or full-match approval.
"""
import argparse, hashlib, json, zipfile
from pathlib import Path
SHA='e36a3a2f0f3ef1cd61ee77fb4e55a0458fdb5247f5bc44881b366cec51a03be2'
def read(path):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        r=json.loads(z.read('result.json'))
    assert r['sha']==SHA
    assert len(r['cases'])==1
    return r['cases'][0]
def state(row):
    return {'t':row['t'],'actors':[{k:a[k] for k in ('team','x','hp','live')} for a in row['actors']],'hits':row['hits'],'errors':row['errors']}
def analyze(old,new):
    assert old['label']==new['label']=='800-lane1'
    a,b=old['trace'],new['trace'];assert a and b
    assert not old['errors'] and not new['errors']
    assert all(t['errors']==0 for t in a+b)
    first_diff=next((i for i,(x,y) in enumerate(zip(a,b)) if state(x)!=state(y)),None)
    if first_diff is None and len(a)!=len(b): first_diff=min(len(a),len(b))
    replay=[v['hp'] for v in b[0]['actors']];assert b[0]['hpWrites']==[]
    cursor=0;events=[];first_pos=first_hp=None
    for i,row in enumerate(b):
        assert row['hpWrites'][:cursor]==events
        for e in row['hpWrites'][cursor:]:
            assert replay[e['index']]==e['before'] and e['stack']
            replay[e['index']]=e['after'];events.append(e)
        cursor=len(events);assert replay==[v['hp'] for v in row['actors']]
        actors=row['actors']
        if first_pos is None and any(abs(actors[j]['x']+actors[j+2]['x']-1)>1e-8 for j in range(2)):first_pos={'step':i,'t':row['t']}
        if first_hp is None and any(actors[j]['hp']!=actors[j+2]['hp'] for j in range(2)):first_hp={'step':i,'t':row['t']}
    return {'source_sha':SHA,'old_steps':len(a),'new_steps':len(b),'mechanics_equal':first_diff is None,'first_difference_step':first_diff,'first_mirror_position_difference':first_pos,'first_mirror_hp_difference':first_hp,'hp_writes':events,'final_hp':replay,'normal_hits':b[-1]['hits'],'scope':'public V310 actual controlled M01 fixture; observer replay + old mechanical comparison; no Phase28 or release approval'}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('old',type=Path);p.add_argument('new',type=Path);p.add_argument('--output',type=Path);a=p.parse_args();r=analyze(read(a.old),read(a.new));s=json.dumps(r,indent=2)
    if a.output:
        with a.output.open('x') as f:f.write(s+'\n')
    print(s)
