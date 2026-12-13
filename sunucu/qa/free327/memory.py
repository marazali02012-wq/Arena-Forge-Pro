"""Run the referee fixture and sample proportional process-tree memory on Linux."""
import sys, subprocess, psutil, time, json
p=subprocess.Popen(['node','--expose-gc',__file__.replace('memory.py','probe.cjs'),*sys.argv[1:]])
root=psutil.Process(p.pid)
peak=chrome=0
while p.poll() is None:
    total=children=0
    for proc in [root]+root.children(recursive=True):
        try:
            size=proc.memory_full_info().pss
            total+=size
            if proc.pid!=root.pid: children+=size
        except psutil.NoSuchProcess: pass
    peak=max(peak,total)
    chrome=max(chrome,children)
    time.sleep(.12)
print(json.dumps(dict(args=sys.argv[1:],peakMiB=round(peak/2**20,1),browserMiB=round(chrome/2**20,1),exit=p.returncode)))
sys.exit(p.returncode)
