"""Derive a separate attribution diagnostic from the unchanged ten-match runner."""
from pathlib import Path
s=Path(__file__).with_name('test.py').read_text()
s=s.replace("width=int(sys.argv[4]) if len(sys.argv)>4 else 800","width=int(sys.argv[4]) if len(sys.argv)>4 else 800\ncount=int(os.environ.get('AFP_REPLAY_COUNT','4'))\nassert 2<=count<=10")
s=s.replace("        pid_by_type=defaultdict(list)","""        pid_by_type=defaultdict(list)
        pss=defaultdict(lambda:defaultdict(int))
        keys={'Pss','Pss_Anon','Pss_File','Pss_Shmem'}
""")
s=s.replace("                pid_by_type[proc['type']].append(proc['id'])","""                pid_by_type[proc['type']].append(proc['id'])
                if proc['type'] in ('renderer','GPU'):
                    try:
                        lines=Path(f"/proc/{proc['id']}/smaps_rollup").read_text().splitlines()
                        fields={i.split(':',1)[0]:int(i.split(':',1)[1].split()[0]) for i in lines if ':' in i and i.split(':',1)[0] in keys}
                        for k,v in fields.items():pss[proc['type']][k]+=v
                    except OSError:pass
""")
s=s.replace("'dom':dom,'rss_kib':","'dom':dom,'pss_kib':{k:dict(v) for k,v in pss.items()},'rss_kib':")
s=s.replace("range(1,11)","range(1,count+1)").replace("if n<10:","if n<count:")
s=s.replace("    cd.send('HeapProfiler.collectGarbage')\n    after_gc=snap()","""    p.wait_for_timeout(8000)
    idle=snap()
    cd.send('HeapProfiler.collectGarbage')
    after_gc=snap()
    bc.send('Memory.simulatePressureNotification',{'level':'critical'})
    p.wait_for_timeout(8000)
    after_pressure=snap()""")
s=s.replace("'after_final_gc':after_gc}","'idle_before_gc':idle,'after_final_gc':after_gc,'after_artificial_pressure':after_pressure}")
Path(__file__).with_name('native-follow.py').write_text(s)
