#!/usr/bin/env python3
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile

mode, width, src, out = sys.argv[1:]
assert width in ('740','800')
assert hashlib.sha256(Path(src).read_bytes()).hexdigest()=='591a4bb8d0caa207abd48b1bb4871dca928bd3b1e6a84d6ac919286e48b94b7b'
sources = {
    'tower':'b04-local-reopen-matrix/tower-reload.py',
    'campaign':'b04-campaign-stage-stability/campaign-reload.py'
}
s=(Path('qa/v317-full-audit') / sources[mode]).read_text()
def replace(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
replace('range(180)','range(440)')
replace("chests:(p.battleChests||[]).filter(Boolean).length,ledger:l",
        "chests:(p.battleChests||[]).filter(Boolean).map(c=>({id:c.id,type:c.type})),guideGiven:!!p.afpGuide?.snap?.given,ledger:l")
replace(" and r['reopen']==[r['after'],r['after']]", "")
s += """
    assert r['drags']>0 and r['reopen'][0]==r['reopen'][1],r
    core=lambda x:{k:v for k,v in x.items() if k not in ('chests','guideGiven')}
    before=r['after'];after=r['reopen'][0]
    assert core(before)==core(after),r
    if before['chests']==after['chests']:
        assert before['guideGiven']==after['guideGiven'],r
    else:
        # The only allowed new item is the identified first home guide gift.
        assert before['chests']==[] and not before['guideGiven'],r
        assert after['guideGiven'] and len(after['chests'])==1 and after['chests'][0]['id'].startswith('afguide-'),r
"""
compile(s,'pve-probe','exec')
with tempfile.TemporaryDirectory(prefix='v317-pve-') as temp:
    runner=Path(temp)/'probe.py'
    runner.write_text(s)
    subprocess.run([sys.executable,'-u',str(runner),src,out,'win',width],check=True)
