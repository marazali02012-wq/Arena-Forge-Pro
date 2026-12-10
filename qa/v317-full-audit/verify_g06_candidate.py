#!/usr/bin/env python3
"""Exact Phase28 G06 grip fallback candidate, source-only."""
import argparse,hashlib,json,shutil,subprocess,sys,tempfile
from pathlib import Path
from candidate_gate import run_candidate_gate
p=argparse.ArgumentParser(description=__doc__);p.add_argument('base',type=Path);p.add_argument('--output',type=Path);p.add_argument('--candidate',type=Path);a=p.parse_args()
root=Path(__file__).resolve().parent
BASE='c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c'; CAND='b655f686b303eaf6cea2b667121abd8a8dd47e62d5c888860577c21945642151'
raw=a.base.read_bytes();assert hashlib.sha256(raw).hexdigest()==BASE;s=raw.decode()
with tempfile.TemporaryDirectory(prefix='g06-candidate-') as d:
 tmp=Path(d);candidate=tmp/'candidate.html';r=subprocess.run(['node',str(root/'g06_grip_candidate.cjs'),str(a.base.resolve()),str(candidate)],check=True,text=True,capture_output=True);primary=json.loads(r.stdout);print('G06 candidate:',json.dumps(primary),flush=True)
 assert primary['candidateHash']==CAND and (primary['rigs'],primary['gripSupported'],primary['cases'],primary['changed'],primary['same'])==(30,1,720,4,716)
 other=run_candidate_gate(root,tmp,candidate,BASE,CAND,())
 result={'candidate':primary,'unrelated_source_gate':other,'visual_gate':'NOT_RUN','release_gate':'NOT_APPROVED','shared_build_changed':False}
 if a.output:
  with a.output.open('x') as f:json.dump(result,f,indent=2)
 if a.candidate:
  with a.candidate.open('xb') as f,candidate.open('rb') as src:shutil.copyfileobj(src,f)
