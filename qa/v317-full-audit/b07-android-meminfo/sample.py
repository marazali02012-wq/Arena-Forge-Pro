"""NI-only B07 snapshot: read one Arena Android process without restarting it."""
import argparse
from datetime import datetime,timezone
import json
from pathlib import Path
import re
import subprocess
import time

LABELS={'Java Heap':'java_heap','Native Heap':'native_heap','Graphics':'graphics','Private Other':'private_other','System':'system'}
PKG=re.compile(r'com\.arenaforgepro\.game(?:\.v[0-9]+test)?')

def parse_summary(text: str, pid: int, package: str) -> dict:
    # Package and PID both guard against parsing retired/restarted processes.
    header=re.findall(r'^\*\* MEMINFO in pid (\d+) \[([^\]]+)\] \*\*\s*$',text,re.M)
    if header!=[(str(pid),package)]:
        raise ValueError('meminfo did not report exactly the requested process')
    found=False
    wanted={}
    for s in text.splitlines():
        s=s.strip()
        if s=='App Summary':
            found=True
            continue
        if not found:
            continue
        if s=='Objects':
            break
        if m:=re.match(r'^(?:TOTAL PSS|TOTAL):\s*([0-9]+)(?:\s|$)',s):
            if 'pss_kib' in wanted:
                raise ValueError('ambiguous total PSS')
            wanted['pss_kib']=int(m[1])
        for key,pat in [('rss_kib',r'\bTOTAL RSS:\s*([0-9]+)'),('swap_pss_kib',r'\bTOTAL SWAP PSS:\s*([0-9]+)')]:
            if m:=re.search(pat,s):
                if key in wanted:
                    raise ValueError('ambiguous '+key)
                wanted[key]=int(m[1])
        if m:=re.match(r'^([^:]+):\s*([0-9]+)(?:\s|$)',s):
            if m[1] in LABELS:
                key=LABELS[m[1]]+'_pss_kib'
                if key in wanted:
                    raise ValueError('ambiguous '+key)
                wanted[key]=int(m[2])
    if not wanted.get('pss_kib'):
        raise ValueError('missing or zero PSS total')
    return wanted

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--package',default='com.arenaforgepro.game.v317test')
    p.add_argument('--serial',help='ADB serial when more than one target is connected')
    p.add_argument('--phase',required=True,choices=['home-cold','battle','home-return','home-idle'])
    p.add_argument('--match',type=int,required=True,choices=range(0,11))
    p.add_argument('--expect-pid',type=int,help='refuse a new app process in the same trial')
    p.add_argument('--out',type=Path,required=True,help='write one new JSON file and one new text file; never overwrite')
    k=p.parse_args()
    if not PKG.fullmatch(k.package):
        p.error('Arena package is required')
    if (k.phase=='home-cold')!=(k.match==0):
        p.error('only home-cold is match zero')
    pre=['adb']+(['-s',k.serial] if k.serial else [])
    def shell(*args):
        return subprocess.run(pre+['shell',*args],check=True,text=True,capture_output=True,timeout=25).stdout
    pid0=shell('pidof',k.package).strip()
    if not pid0.isdigit() or (k.expect_pid is not None and int(pid0)!=k.expect_pid):
        raise SystemExit('missing, ambiguous, or changed app PID')
    stamp=datetime.now(timezone.utc).isoformat()
    t=time.monotonic()
    raw=shell('dumpsys','meminfo','-s',pid0)
    elapsed=round((time.monotonic()-t)*1000)
    if shell('pidof',k.package).strip()!=pid0:
        raise SystemExit('app process changed during snapshot')
    data=parse_summary(raw,int(pid0),k.package)
    # qemu flag is a lower-bound detection; unknown does not imply physical.
    qemu=shell('getprop','ro.kernel.qemu').strip()
    if shell('getprop','ro.boot.qemu').strip()=='1':
        qemu='1'
    payload={'utc':stamp,'phase':k.phase,'match':k.match,'pid':int(pid0),'package':k.package,
             'android_sdk':shell('getprop','ro.build.version.sdk').strip(),'device_class':'emulator' if qemu=='1' else 'unclassified',
             'sample_ms':elapsed,'scope':'app-process-only; isolated WebView renderer not included',**data}
    raw_path=k.out.with_suffix('.meminfo.txt')
    if k.out.exists() or raw_path.exists():
        raise SystemExit('refusing to overwrite evidence')
    with raw_path.open('x') as out:
        out.write(raw)
    with k.out.open('x') as out:
        json.dump(payload,out,indent=2);out.write('\n')
if __name__=='__main__':
    main()
