#!/usr/bin/env python3
"""Analyze controlled public V310 position traces; no current release acceptance."""
import json,zipfile,argparse,hashlib
from pathlib import Path
SHA='e36a3a2f0f3ef1cd61ee77fb4e55a0458fdb5247f5bc44881b366cec51a03be2'
def read(p):
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None
  r=json.loads(z.read('result.json'))
 assert r['sha']==SHA
 return r['cases']
def mechanical(r):
 return [r['t'],[[a[k] for k in ['team','x','hp','live']] for a in r['actors']],r['hits'],r['errors']]
def analyze(old,new):
 assert len(old)==1 and len(new)==2
 assert [c['label'] for c in new]==['800-lane1-original','800-lane1-neutral']
 a=old[0]['trace'];b=new[0]['trace'];assert len(a)==len(b)
 assert [mechanical(r) for r in a]==[mechanical(r) for r in b], 'observer changed mechanics'
 out=[]
 for c in new:
  trace=c['trace'];assert not c['errors'] and all(r['errors']==0 for r in trace)
  xs=[a['x'] for a in trace[0]['actors']]; hp=[a['hp'] for a in trace[0]['actors']]; xc=hc=0;first_x=first_hp=None
  for i,r in enumerate(trace):
   xe=r['xWrites'][xc:];he=r['hpWrites'][hc:]
   for e in xe:
    assert xs[e['index']]==e['before'] and e['stack'];xs[e['index']]=e['after']
   for e in he:
    assert hp[e['index']]==e['before'] and e['stack'];hp[e['index']]=e['after']
   xc=len(r['xWrites']);hc=len(r['hpWrites']);assert xs==[a['x'] for a in r['actors']] and hp==[a['hp'] for a in r['actors']]
   if first_x is None and any(abs(xs[j]+xs[j+2]-1)>1e-8 for j in range(2)):
    first_x={'step':i,'time':r['t'],'before':[a['x'] for a in trace[i-1]['actors']] if i else None,'after':xs.copy(),'writes':xe}
   if first_hp is None and any(hp[j]!=hp[j+2] for j in range(2)):
    first_hp={'step':i,'time':r['t'],'hp':hp.copy(),'writes':he}
  out.append({'label':c['label'],'steps':len(trace),'fixture':trace[0]['fixture'],'x_writes':xc,'hp_writes':hc,'first_x_difference':first_x,'first_hp_difference':first_hp,'last_hp':hp,'last_x':xs,'normal_hits':trace[-1]['hits'],'dot_adds':trace[-1]['dotAdds'],'damage_calls':trace[-1]['damageCalls']})
 return {'source_sha':SHA,'original_observer_parity':True,'cases':out,'scope':'public V310 controlled M01 fixture; actual browser trace; no Phase28 or release approval'}
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('old',type=Path);p.add_argument('new',type=Path);p.add_argument('--output',type=Path);a=p.parse_args();r=analyze(read(a.old),read(a.new));s=json.dumps(r,indent=2);print(s)
 if a.output:
  with a.output.open('x') as f:f.write(s+'\n')
