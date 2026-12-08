"""Analyze a same-process, fixed-cadence native Android app PSS series."""
import argparse
from datetime import datetime
import json
from pathlib import Path
from statistics import median

SCOPE='app-process-only; isolated WebView renderer not included'
KEYS=('pss_kib','rss_kib','swap_pss_kib','native_heap_pss_kib','graphics_pss_kib','java_heap_pss_kib','private_other_pss_kib')

def analyze(data):
    wanted=[('home-cold',0)]+[('home-return',n) for n in range(1,11)]+[('home-idle',10)]
    if [(r.get('phase'),r.get('match')) for r in data] != wanted:
        raise ValueError('expected ordered home-cold, returns 1–10, then home-idle')
    key=data[0]['pid'],data[0]['package'],data[0]['android_sdk'],data[0]['device_class']
    if not isinstance(key[0],int) or key[0]<1 or not key[1] or not key[2]:
        raise ValueError('missing process attribution')
    timestamps=[]
    for r in data:
        if (r.get('pid'),r.get('package'),r.get('android_sdk'),r.get('device_class'))!=key or r.get('scope')!=SCOPE:
            raise ValueError('unmatched process or scope')
        if type(r.get('pss_kib')) is not int or r['pss_kib']<=0:
            raise ValueError('invalid PSS')
        t=datetime.fromisoformat(r['utc'])
        if t.tzinfo is None or (timestamps and t<=timestamps[-1]):
            raise ValueError('timestamps must be ordered, timezone known')
        timestamps.append(t)
    idle=(timestamps[-1]-timestamps[-2]).total_seconds()
    if idle<60:
        raise ValueError('match 10 idle must follow at least 60 seconds later')
    def compare(metric):
        s=[r.get(metric) for r in data]
        if not all(type(v) is int and v>=0 for v in s):
            return None
        early,late=median(s[1:4]),median(s[8:11])
        return dict(home_cold=s[0],early_home_median=early,late_home_median=late,late_minus_early=late-early,
                    home_10=s[10],home_10_idle=s[11],idle_minus_home_10=s[11]-s[10])
    return {'scope':SCOPE,'package':key[1],'sdk':key[2],'device_class':key[3],
            'after_10_idle_seconds':idle,'units':'KiB','metrics':{m:compare(m) for m in KEYS}}

def main():
    p=argparse.ArgumentParser()
    p.add_argument('samples',type=Path,nargs=12,help='ordered JSON files from the sampler')
    a=p.parse_args()
    print(json.dumps(analyze([json.loads(f.read_text()) for f in a.samples]),indent=2))

if __name__=='__main__':
    main()
