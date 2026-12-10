#!/usr/bin/env python3
"""Build standalone G08 candidate and rerun unrelated source probes, without changing shared build.
Only the exact SHA assertion is rebased in temporary test copies. G08 baseline probe is
replaced by the stronger actual candidate test; official Phase28 gate stays unchanged.
"""
import argparse, hashlib, json, shutil, subprocess, sys, tempfile
from pathlib import Path
from candidate_gate import run_candidate_gate
p=argparse.ArgumentParser(description=__doc__);p.add_argument('base',type=Path);p.add_argument('--output',type=Path);p.add_argument('--candidate',type=Path);a=p.parse_args()
ROOT=Path(__file__).resolve().parent
BASE='c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c'
CAND='cccf26177b0c4f8651bc491b7ed3a4eab517917fcb93d40caab535fefbfcdf0b'
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
assert sha(a.base)==BASE
with tempfile.TemporaryDirectory(prefix='g08-candidate-') as d:
    tmp=Path(d);candidate=tmp/'candidate.html'
    r=subprocess.run(['node',str(ROOT/'g08_candidate_verify.cjs'),str(a.base.resolve()),str(candidate)],check=True,capture_output=True,text=True)
    primary=json.loads(r.stdout);print('G08 direct candidate:',json.dumps(primary),flush=True);assert sha(candidate)==CAND
    assert (primary['rosterIds'],primary['cases'],primary['fixed'],primary['same'],primary['preserved'],primary['queue'])==(59,9558,1416,8142,180,18)
    other=run_candidate_gate(ROOT,tmp,candidate,BASE,CAND,('G08',))
    report={'candidate_sha256':CAND,'base_sha256':BASE,'G08':primary,'other_source_checks':other,'visual_gate':'NOT_RUN','release_gate':'NOT_APPROVED','shared_build_changed':False}
    if a.output:
        with a.output.open('x') as f:json.dump(report,f,indent=2)
    if a.candidate:
        with a.candidate.open('xb') as f, candidate.open('rb') as src:shutil.copyfileobj(src,f)
    print('G08 direct + current unrelated source groups PASS; actual visual and match acceptance OPEN')
