"""Run using PYTHONPATH directed to the verified-merge compose.py from 614c344."""
import json,mmap,sys
from pathlib import Path
from compose import validate,replace,chunks,digest
from gate import inspect_html,COMBINED

p=Path(sys.argv[1])
with p.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as mm:
    core,_=validate([(mm,0,len(mm))])
    assert digest(core)==COMBINED
    try:inspect_html(chunks(core),777,316)
    except ValueError as exc:stale=str(exc)
    else:raise RuntimeError('unversioned exact source must fail')
    a=b'<meta name="afp-build" content="v3.60.316" />';b=b'<title>Arena Forge Pro v3.60.316</title>'
    stamped=replace(replace(core,a,a.replace(b'316',b'777')),b,b.replace(b'316',b'777'))
    passed=inspect_html(chunks(stamped),777,316)
    buf,start,end=stamped[-1]
    assert end-start>500
    mid=end-500
    wrong=b'0' if buf[mid]!=48 else b'1'
    bad=stamped[:-1]+[(buf,start,mid),(wrong,0,1),(buf,mid+1,end)]
    assert digest(bad)!=digest(stamped)
    try:inspect_html(chunks(bad),777,316)
    except ValueError as exc:tamper=str(exc)
    else:raise RuntimeError('modified gameplay bytes accepted')
print(json.dumps({'exact_candidate_sha256':COMBINED,'exact_candidate_v316_as_new_release_rejected':stale,
 'hypothetical_only_version_777_stamps_pass':passed,'test_floor_316_is_not_current_Play_floor':True,
 'one_other_byte_rejected':tamper,'html_written':False,'package_built':False},indent=2))
