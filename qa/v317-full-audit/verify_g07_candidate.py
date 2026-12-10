#!/usr/bin/env python3
"""Build standalone G07 candidate and rerun unrelated source probes, without changing shared build.
Only the exact SHA assertion is rebased in temporary test copies. G07 baseline probe is
replaced by the stronger actual candidate test; official Phase28 gate stays unchanged.
"""
import argparse, hashlib, json, shutil, subprocess, sys, tempfile
from pathlib import Path
from candidate_gate import run_candidate_gate
p=argparse.ArgumentParser(description=__doc__);p.add_argument('base',type=Path);p.add_argument('--output',type=Path);p.add_argument('--candidate',type=Path);a=p.parse_args()
ROOT=Path(__file__).resolve().parent
BASE='c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c'
CAND='b2dc8dad33ad775d33ee13e49c63562cf14dc1cfccdc580df23497278fd1fde5'
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
assert sha(a.base)==BASE
with tempfile.TemporaryDirectory(prefix='g07-candidate-') as d:
    tmp=Path(d);candidate=tmp/'candidate.html'
    r=subprocess.run(['node',str(ROOT/'g07_hud_verify.cjs'),str(a.base.resolve()),str(candidate)],check=True,capture_output=True,text=True)
    primary=json.loads(r.stdout);print('G07 direct candidate:',json.dumps(primary),flush=True);assert sha(candidate)==CAND
    assert (primary['sequences'],primary['frames'],primary['fixed'],primary['equal'])==(288,9216,4608,4608)
    assert primary['newRange']==0 and primary['oldRange']>0
    other=run_candidate_gate(ROOT,tmp,candidate,BASE,CAND,('G07',))
    report={'candidate_sha256':CAND,'base_sha256':BASE,'G07':primary,'other_source_checks':other,'visual_gate':'NOT_RUN','release_gate':'NOT_APPROVED','shared_build_changed':False}
    if a.output:
        with a.output.open('x') as f:json.dump(report,f,indent=2)
    if a.candidate:
        with a.candidate.open('xb') as f, candidate.open('rb') as src:shutil.copyfileobj(src,f)
    print('G07 direct + current unrelated source groups PASS; actual visual and match acceptance OPEN')
