#!/usr/bin/env python3
"""Compare real browser traces of order and phase fixture interventions."""
import argparse, json, zipfile, hashlib
from pathlib import Path
SHA='e36a3a2f0f3ef1cd61ee77fb4e55a0458fdb5247f5bc44881b366cec51a03be2'
def read(path):
 with zipfile.ZipFile(path) as z:
  assert z.testzip() is None
  r=json.loads(z.read('result.json'))
  frames=sum(n.endswith(('.jpg','.png')) for n in z.namelist())
 assert r['sha']==SHA
 assert frames==sum(len(c['trace']) for c in r['cases'])
 return r['cases'],frames

def mechanical(row):
 return (row['t'],[tuple(a[k] for k in ('team','x','hp','live')) for a in row['actors']],row['hits'],row['errors'])

def parity(row):
 return [row['actors'][i]['x']+row['actors'][i+2]['x']-1 for i in range(2)]

def analyze(old,cases):
 assert len(old)==2 and len(cases)==3
 assert [c['label'] for c in cases]==['800-lane1-neutral-'+v for v in ('base','reverse70','phase-match')]
 b,r,p=[c['trace'] for c in cases];assert len(b)>=71 and len(r)>=71 and len(p)>=71
 assert [mechanical(t) for t in old[1]['trace']]==[mechanical(t) for t in b]
 assert [mechanical(t) for t in b[:70]]==[mechanical(t) for t in r[:70]]
 assert b[70]['orders'][-1]['order']==r[70]['orders'][-1]['order'][::-1]
 rows=[]
 for c in cases:
  trace=c['trace'];assert not c['errors'] and all(t['errors']==0 for t in trace)
  assert trace[0]['fixture']['heroes']==['valen','valen'];assert not trace[-1]['dotAdds']
  xp=[a['x'] for a in trace[0]['actors']];hp=[a['hp'] for a in trace[0]['actors']];xc=hc=0
  for t in trace:
   for e in t['xWrites'][xc:]:assert xp[e['index']]==e['before'];xp[e['index']]=e['after']
   for e in t['hpWrites'][hc:]:assert hp[e['index']]==e['before'];hp[e['index']]=e['after']
   xc=len(t['xWrites']);hc=len(t['hpWrites']);assert xp==[a['x'] for a in t['actors']];assert hp==[a['hp'] for a in t['actors']]
  first=next((i for i,t in enumerate(trace) if max(abs(v) for v in parity(t))>1e-8),None)
  diff=next((i for i,(x,y) in enumerate(zip(b,trace)) if mechanical(x)!=mechanical(y)),None)
  if diff is None and len(b)!=len(trace):diff=min(len(b),len(trace))
  t=trace[70];writes=t['xWrites'][len(trace[69]['xWrites']):]
  rows.append({'label':c['label'],'steps':len(trace),'phases':trace[0]['fixture']['phases'],'first_mirror_difference':first,'first_difference_from_base':diff,'step70_order':t['orders'][-1]['order'],'step70_x':[a['x'] for a in t['actors']],'step70_parity':parity(t),'step70_writes':writes,'last_parity':parity(trace[-1]),'last_hp':hp,'x_writes':xc,'hp_writes':hc})
 assert rows[2]['phases'][0]==rows[2]['phases'][2] and rows[2]['phases'][1]==rows[2]['phases'][3]
 return {'source_sha':SHA,'old_baseline_equal':True,'reverse_pre70_equal':True,'cases':rows,'scope':'actual controlled public V310 browser trace only; no current build or release approval'}
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('old',type=Path);p.add_argument('new',type=Path);p.add_argument('--output',type=Path);a=p.parse_args();old,_=read(a.old);new,frames=read(a.new);r=analyze(old,new);r['frames']=frames;r['artifact_sha256']=hashlib.file_digest(a.new.open('rb'),'sha256').hexdigest();s=json.dumps(r,indent=2);print(s)
 if a.output:
  with a.output.open('x') as f:f.write(s+'\n')
