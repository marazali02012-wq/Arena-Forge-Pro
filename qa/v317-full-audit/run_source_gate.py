#!/usr/bin/env python3
"""Phase 28 source-only QA gate; never grants visual or release acceptance."""
import argparse, hashlib, json, subprocess, sys, time
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__);p.add_argument('html',type=Path);p.add_argument('--output',type=Path);a=p.parse_args()
base=Path(__file__).resolve().parent
sha=hashlib.file_digest(a.html.open('rb'),'sha256').hexdigest()
if sha!='c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c':
    sys.exit('BLOCKED: unapproved source hash; rebase each probe first')
# In the repository the first two probes are in subdirectories; local copies may be flat.
def probe(rel):
    path=base/rel
    return path if path.is_file() else base/path.name
checks=[('G04',['node',probe('q06-hit-truth/g04-source-regression.cjs')],{'passed':360,'mutantsRejected':72}),('G02',['node',probe('v319-visual-candidate/g02-phase-trace.cjs')],{'outerLaneEqual':4,'centerLaneDivergence':2}),('G08',['node',probe('g08-edge-death.cjs')],{'cases':810,'changed':12,'unchanged':798}),('G07',['python3',probe('g07_paw_metadata.py')],{'walkingComparisons':1536,'otherComparisons':1856}),('G03',['node',probe('g03-depth-gate.cjs')],{'cases':2160,'positive':32,'mutantsRejected':8}),('R12',['node',probe('method_r12_pilot.cjs')],{'deltaMinimal':3,'strideComparisons':144,'bridgeEnvelopeChecks':32,'performanceCalls':70000}),('R11',['node',probe('method_r11_pilot.cjs')],{'spatialComparisons':432,'staleRejected':1,'stateCases':192,'pairCases':12,'pairCoverage':92,'traceMutantsRejected':1}),('ASSETS',['python3',probe('method_asset_pilot.py')],{'assetCount':6,'exactSavingPositive':True,'motionComparisons':256,'noninitialSelected':22}),('EXPLORER',['node',probe('method_explorer_pilot.cjs')],{'explorerStates':90,'explorerTransitions':8190,'policyComparisons':240,'policyActive':120,'fullTransitions':10240,'cardIDs':59,'reachedIDs':59}),('NET_ECON',['node',probe('method_network_economy.cjs')],{'receiptOrders':48,'concedeRollback':4,'conflicts':2,'modeEvents':9000,'capChecks':9}),('REWARD_ROUTE',['node',probe('method_reward_routing.cjs')],{'routing':1008,'excluded':774,'isolated':72,'awardScenarios':9,'stageChecks':7}),('G03_LIVE',['node',probe('g03_live_order.cjs')],{'checked':288,'barrierChecks':24,'mutants':12,'unusedDepthCuts':True})]
report={'source_sha256':sha,'scope':'source-only controlled probes; not gameplay, visual, device or release acceptance','checks':[]}
for name,cmd,expected in checks:
    t=time.monotonic();r=subprocess.run([*map(str,cmd),str(a.html.resolve())],capture_output=True,text=True,timeout=120)
    rows=[json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')];actual=rows[-1] if rows else {}
    ok=r.returncode==0 and all(actual.get(k)==v for k,v in expected.items());report['checks'].append({'name':name,'probe_ok':ok,'seconds':round(time.monotonic()-t,3),'actual':actual,'stderr':r.stderr[-1000:]});print(name,'PASS probe' if ok else 'FAIL probe',flush=True)
    if name in ('R12','R11','ASSETS','EXPLORER','NET_ECON'):report['checks'][-1]['pilot_details']=rows[:-1]
report['probe_gate_pass']=all(x['probe_ok'] for x in report['checks']);report['visual_gate']='NOT_RUN';report['release_gate']='NOT_APPROVED';report['open_issues']=['G02 divergence reproduced in fixture, original 88/89 unresolved','G08 and G07 candidates not integrated','G03 raster/GL verification outstanding']
if a.output:
    with a.output.open('x') as f:json.dump(report,f,indent=2)
print(json.dumps(report));sys.exit(0 if report['probe_gate_pass'] else 1)
