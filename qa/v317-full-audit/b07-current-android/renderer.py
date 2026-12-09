"""Android KVM only: attribute one isolated renderer to the exact Arena app PID."""
import argparse
from datetime import datetime, timezone
import json
import re
from statistics import median
import subprocess
import time

PROC=r'ProcessRecord\{([\w]+) (\d+):([^/\s}]+)/([^\s}]+)\}'
SERVICE=r'\* ServiceRecord\{\S+ u\d+ \S*/(?:[\w.]*\.)?SandboxedProcessService\w*[:\w.-]*(?=\s|})'
def identify(raw, host_pid, package):
    candidates={}
    for block in re.split(r'(?m)^\s*\* ServiceRecord\{',raw)[1:]:
        block='* ServiceRecord{'+block
        if not re.match(SERVICE,block):
            continue
        hosts={(int(p),n) for _,p,n,_ in re.findall(
            r'(?m)^\s*\* Client AppBindRecord\{\S+ '+PROC,block)}
        if hosts!={(host_pid,package)}:
            continue
        rec=re.findall(r'(?m)^\s*app='+PROC,block)
        if len(rec)!=1:
            continue
        record,pid,name,user=rec[0]
        pid=int(pid)
        if pid<=0 or pid==host_pid or ':sandboxed_process' not in name or not re.search(r'i\d+$',user):
            continue
        candidates[(pid,record)]={'pid':pid,'name':name,'record':record}
    return next(iter(candidates.values())) if len(candidates)==1 else None

def parse_metrics(raw,pid,name):
    headers=re.findall(r'(?m)^\*\* MEMINFO in pid (\d+) \[([^\]]+)\] \*\*\s*$',raw)
    if headers!=[(str(pid),name)] or 'App Summary' not in raw:
        raise ValueError('renderer meminfo identity not verified')
    section=raw.split('App Summary',1)[1].split('Objects',1)[0]
    pss=re.findall(r'(?m)^\s*(?:TOTAL PSS|TOTAL):\s*(\d+)(?=\s|$)',section)
    rss=re.findall(r'\bTOTAL RSS:\s*(\d+)(?=\s|$)',section)
    if len(pss)!=1 or len(rss)!=1 or not int(pss[0]) or not int(rss[0]):
        raise ValueError('invalid renderer PSS/RSS totals')
    return int(pss[0]),int(rss[0])

def aggregate(app,renderers):
    valid=[r for r in renderers if r]
    identities={(r['pid'],r['record'],r['name']) for r in valid}
    report={'points':len(valid),'expected_points':12,'comparable':False}
    if len(app)!=12 or len(renderers)!=12 or len(valid)!=12 or len(identities)!=1:
        return {**report,'renderer_identity_count':len(identities),'reason':'missing or changed renderer; no paired estimate'}
    report.update(comparable=True,renderer_pid=valid[0]['pid'])
    for key in ('pss_kib','rss_kib'):
        a=[d[key] for d in app]
        b=[d[key] for d in valid]
        def summary(x):
            early,late=median(x[1:4]),median(x[8:11])
            return {'home_cold':x[0],'early_result_median':early,'late_result_median':late,
                    'late_minus_early':late-early,'result_1':x[1],'result_10':x[10],
                    'result_10_idle':x[11],'idle_minus_result_10':x[11]-x[10]}
        report['renderer_'+key]=summary(b)
        if key=='pss_kib': # RSS double-counts shared pages. Do not sum it.
            report['paired_pss_kib']=summary([x+y for x,y in zip(a,b)])
    return report

def observe(host_pid,package):
    def adb(*args):
        return subprocess.run(['adb','shell',*args],check=True,capture_output=True,text=True,timeout=7).stdout
    def probe():
        return identify(adb('dumpsys','activity','services','SandboxedProcessService'),host_pid,package)
    started=time.monotonic()
    before=probe()
    if not before:
        return {'reason':'no unique bound WebView renderer in Android service snapshot'}
    raw=adb('dumpsys','meminfo','-s',str(before['pid']))
    pss,rss=parse_metrics(raw,before['pid'],before['name'])
    if probe()!=before or adb('pidof',package).strip()!=str(host_pid):
        return {'reason':'service binding changed during snapshot'}
    return {**before,'pss_kib':pss,'rss_kib':rss,'observed_utc':datetime.now(timezone.utc).isoformat(),
            'sample_ms':round((time.monotonic()-started)*1000)}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('pid',type=int);p.add_argument('package')
    args=p.parse_args()
    try: print(json.dumps(observe(args.pid,args.package)))
    except (ValueError,subprocess.SubprocessError) as e:
        print(json.dumps({'reason':str(e)[:180]}))
