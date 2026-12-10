#!/usr/bin/env python3
"""Exact Phase28 G05 clipping metadata candidate and independent asset audit, source-only."""
import argparse,base64,hashlib,io,json,shutil,subprocess,sys,tempfile
from pathlib import Path
from PIL import Image
p=argparse.ArgumentParser(description=__doc__);p.add_argument('base',type=Path);p.add_argument('--output',type=Path);p.add_argument('--candidate',type=Path);a=p.parse_args()
root=Path(__file__).resolve().parent
BASE='c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c'; CAND='4599accc079a80719d9641d0da3cac36f1950f0fe8f8cf42c52447c2865a25ff'
raw=a.base.read_bytes();assert hashlib.sha256(raw).hexdigest()==BASE;s=raw.decode()
def obj(k):return json.JSONDecoder().raw_decode(s[s.index(k)+len(k):])[0]
atlases,bounds=obj('const afBulkAtlases='),obj('const afV318AtlasBounds=');assets=[]
for name,d in atlases.items():
 data=base64.b64decode(d['src'].split(',')[1]);assert hashlib.sha256(data).hexdigest()==d['sha256'];im=Image.open(io.BytesIO(data)).convert('RGBA');cell=d['cell'];assert im.width==cell*8;maxerr=0;edge=0
 for i,b in enumerate(bounds[name]['bounds']):
  frame=im.crop((i%8*cell,i//8*cell,(i%8+1)*cell,(i//8+1)*cell));box=frame.getchannel('A').point(lambda v:255 if v>32 else 0).getbbox();assert box
  maxerr=max(maxerr,max(abs(x-y) for x,y in zip(box,b)));edge+=int(box[0]==0 or box[1]==0 or box[2]==cell or box[3]==cell)
 assets.append({'id':name,'frames':len(bounds[name]['bounds']),'max_alpha32_bbox_difference_px':maxerr,'edge_touching_frames':edge})
assert len(assets)==5 and sum(x['frames'] for x in assets)==224
print('Asset audit:',json.dumps(assets),flush=True)
probes=['q06-hit-truth/g04-source-regression.cjs','v319-visual-candidate/g02-phase-trace.cjs','g08-edge-death.cjs','g07_paw_metadata.py','g03-depth-gate.cjs','method_r12_pilot.cjs','method_r11_pilot.cjs','method_asset_pilot.py','method_explorer_pilot.cjs','method_network_economy.cjs','method_reward_routing.cjs']
def locate(name):
 x=root/name;return x if x.is_file() else root/x.name
with tempfile.TemporaryDirectory(prefix='g05-candidate-') as d:
 tmp=Path(d);candidate=tmp/'candidate.html';r=subprocess.run(['node',str(root/'g05_sink_candidate.cjs'),str(a.base.resolve()),str(candidate)],check=True,text=True,capture_output=True);primary=json.loads(r.stdout);print('G05 candidate:',json.dumps(primary),flush=True)
 assert primary['candidateHash']==CAND and (primary['unchanged'],primary['selected'],primary['changed'],primary['complete'],primary['selectionParity'],primary['fallback'])==(1344,606,282,6,240,240)
 for name in probes:
  src=locate(name).read_text();assert src.count(BASE)==(0 if name.endswith('g04-source-regression.cjs') else 1),name
  target=tmp/Path(name).name;target.write_text(src.replace(BASE,CAND));assert target.read_text().replace(CAND,BASE)==src
 gate=(root/'run_source_gate.py').read_text();assert gate.count(BASE)==1;(tmp/'run_source_gate.py').write_text(gate.replace(BASE,CAND));report=tmp/'other.json'
 subprocess.run([sys.executable,str(tmp/'run_source_gate.py'),str(candidate),'--output',str(report)],check=True)
 other=json.loads(report.read_text());assert len(other['checks'])==11 and other['probe_gate_pass']
 result={'candidate':primary,'assets':assets,'unrelated_source_gate':other,'visual_gate':'NOT_RUN','release_gate':'NOT_APPROVED','shared_build_changed':False}
 if a.output:
  with a.output.open('x') as f:json.dump(result,f,indent=2)
 if a.candidate:
  with a.candidate.open('xb') as f,candidate.open('rb') as src:shutil.copyfileobj(src,f)
