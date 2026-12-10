#!/usr/bin/env python3
"""Build standalone G08 candidate and rerun unrelated source probes, without changing shared build.
Only the exact SHA assertion is rebased in temporary test copies. G08 baseline probe is
replaced by the stronger actual candidate test; official Phase28 gate stays unchanged.
"""
import argparse, hashlib, json, shutil, subprocess, sys, tempfile
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__);p.add_argument('base',type=Path);p.add_argument('--output',type=Path);p.add_argument('--candidate',type=Path);a=p.parse_args()
ROOT=Path(__file__).resolve().parent
BASE='c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c'
CAND='cccf26177b0c4f8651bc491b7ed3a4eab517917fcb93d40caab535fefbfcdf0b'
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
assert sha(a.base)==BASE
probes=[('q06-hit-truth/g04-source-regression.cjs'),('v319-visual-candidate/g02-phase-trace.cjs'),'g07_paw_metadata.py','g03-depth-gate.cjs','method_r12_pilot.cjs','method_r11_pilot.cjs','method_asset_pilot.py','method_explorer_pilot.cjs','method_network_economy.cjs','method_reward_routing.cjs']
def locate(name):
    path=ROOT/name
    return path if path.is_file() else ROOT/path.name
with tempfile.TemporaryDirectory(prefix='g08-candidate-') as d:
    tmp=Path(d);candidate=tmp/'candidate.html'
    r=subprocess.run(['node',str(ROOT/'g08_candidate_verify.cjs'),str(a.base.resolve()),str(candidate)],check=True,capture_output=True,text=True)
    primary=json.loads(r.stdout);print('G08 direct candidate:',json.dumps(primary),flush=True);assert sha(candidate)==CAND
    assert (primary['rosterIds'],primary['cases'],primary['fixed'],primary['same'],primary['preserved'],primary['queue'])==(59,9558,1416,8142,180,18)
    # These are the exact ten unrelated probes, with only the expected input hash updated.
    for name in probes:
        src=locate(name).read_text();assert src.count(BASE)==(0 if name.endswith("g04-source-regression.cjs") else 1),name
        path=tmp/Path(name).name;path.write_text(src.replace(BASE,CAND));assert path.read_text().replace(CAND,BASE)==src
    gate=(ROOT/'run_source_gate.py').read_text();assert gate.count(BASE)==1
    skip="('G08',['node',probe('g08-edge-death.cjs')],{'cases':810,'changed':12,'unchanged':798}),"
    assert gate.count(skip)==1
    gate=gate.replace(BASE,CAND).replace(skip,'')
    (tmp/'run_source_gate.py').write_text(gate)
    result=tmp/'result.json';subprocess.run([sys.executable,str(tmp/'run_source_gate.py'),str(candidate),'--output',str(result)],check=True)
    other=json.loads(result.read_text());assert len(other['checks'])==10 and other['probe_gate_pass']
    report={'candidate_sha256':CAND,'base_sha256':BASE,'G08':primary,'other_source_checks':other,'visual_gate':'NOT_RUN','release_gate':'NOT_APPROVED','shared_build_changed':False}
    if a.output:
        with a.output.open('x') as f:json.dump(report,f,indent=2)
    if a.candidate:
        with a.candidate.open('xb') as f, candidate.open('rb') as src:shutil.copyfileobj(src,f)
    print('G08 direct + 10 unrelated source groups PASS; actual visual and match acceptance OPEN')
