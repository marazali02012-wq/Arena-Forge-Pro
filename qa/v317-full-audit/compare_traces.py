#!/usr/bin/env python3
"""Compare actual captured paired M01 traces; does not grant visual acceptance."""
import argparse,json,math
from pathlib import Path
BASE='c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c'
CAND='d413d237e402b7567c3390716b25d78325555582e3688f238a2665d23ffa4447'
def compare(a,b,expected_candidate=CAND):
 assert a['sha']==BASE and b['sha']==expected_candidate,'wrong hashes'
 ac,bc=a['cases'],b['cases'];assert ac and [c['label'] for c in ac]==[c['label'] for c in bc],'different case order or missing cases'
 def project(t):
  return {'t':t['t'],'actors':[{k:x[k] for k in ('team','x','hp','live')} for x in t['actors']],'hits':t['hits'],'errors':t['errors'],**{k:t[k] for k in ('specialHits','graves') if k in t}}
 rows=[]
 for x,y in zip(ac,bc):
  u,v=x['trace'],y['trace'];assert u and v and u[-1]['hits'] and v[-1]['hits'],'missing combat hit'
  assert not x['errors'] and not y['errors'] and all(t['errors']==0 for t in u+v),'runtime errors'
  assert project(x['initial'])==project(u[0]) and project(y['initial'])==project(v[0]),'inconsistent initial trace'
  diff=None
  for i,(m,n) in enumerate(zip(u,v)):
   m,n=project(m),project(n)
   if m!=n:
    diff={'step':i,'base':m,'candidate':n,'fields':[k for k in m if m[k]!=n[k]]};break
  if diff is None and len(u)!=len(v):diff={'step':min(len(u),len(v)),'fields':['trace_length'],'base_length':len(u),'candidate_length':len(v)}
  rows.append({'label':x['label'],'base_steps':len(u),'candidate_steps':len(v),'first_difference':diff,'mechanical_parity':diff is None})
 return {'cases':rows,'all_equal':all(r['mechanical_parity'] for r in rows),'visual_gate':'NOT_REVIEWED','release_gate':'NOT_APPROVED'}
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('base',type=Path);p.add_argument('candidate',type=Path);p.add_argument('--output',type=Path);a=p.parse_args()
 r=compare(json.loads(a.base.read_text()),json.loads(a.candidate.read_text()));s=json.dumps(r,indent=2)
 if a.output:
  with a.output.open('x') as f:f.write(s+'\n')
 print(s);raise SystemExit(0 if r['all_equal'] else 1)
