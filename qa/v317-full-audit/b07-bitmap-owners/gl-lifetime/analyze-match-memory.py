"""Define comparable checkpoints and split PSS components. Does not turn an incomplete run green."""
import json,sys
from pathlib import Path
from statistics import median
f=Path(sys.argv[1]);d=json.loads(f.read_text())
size=1024
def convert(f):
    return round(f/size,2)
def snap(v):
    r=v['pss_kib']['renderer']
    assert abs(r['Pss']-sum(r[x] for x in ('Pss_Anon','Pss_File','Pss_Shmem')))<8,r
    return dict(pss_mib=convert(r['Pss']),anonymous_mib=convert(r['Pss_Anon']),
        file_mib=convert(r['Pss_File']),shared_mib=convert(r['Pss_Shmem']),
        rss_mib=convert(v['rss_kib']['renderer']),heap_mib=convert(v['heap_bytes']/1024),
        backing_mib=convert(v['array_buffer_bytes']/1024),atlas_mib=convert(v['atlas']['bytes']/1024),
        renderer_pid=v['pids']['renderer'])
rows=[{'match':r['match'],'v':r['result']['v'],'end':snap(r['end'])} for r in d['rows']]
fields=list(rows[0]['end'])[:-1]
def metrics(rows):
 return {k:round(median(r['end'][k] for r in rows),2) for k in fields}
early=metrics(rows[:3]); late=metrics(rows[-3:])
menu={k:snap(d[k]) for k in ['menu','menu_early','menu_after_15s','menu_after_60s'] if k in d}
complete=(f.name=='result-final.json' and len(rows)==10 and not d['errors'] and len(menu)==3 and
    len({tuple(r['end']['renderer_pid']) for r in rows})==1 and f.parent.with_suffix('.exit').read_text().strip()=='0')
print(json.dumps(dict(complete=complete,hash=d['sha256'],match_count=len(rows),
    each=rows,median_first3=early,median_last3=late,median_diff={k:round(late[k]-early[k],2) for k in fields},menu=menu),indent=2))
