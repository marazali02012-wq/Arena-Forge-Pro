#!/usr/bin/env python3
import concurrent.futures as cf
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

HERE=Path(__file__).resolve().parent
SOURCES=(HERE.parent/'kolosus-damage-source'/'fixed740'/'coverage.json',
         HERE.parent/'kolosus-damage-source'/'fixed800'/'coverage.json',
         HERE.parent/'kolosus-damage-source'/'heal740'/'coverage.json')
assert (HERE/'receipt.py').exists(),'no persistent result writer'
from receipt import init, seal, read

def child(db,manifest,crash=None):
    p=Path(manifest)
    val=json.loads(p.read_text())
    def fail():
        if crash=="before": os._exit(93)
    r=seal(db,p.stem,val,post_insert=fail)
    if crash=="after": os._exit(94)
    print(json.dumps(r))

if len(sys.argv)>1:
    child(*sys.argv[1:3],crash=sys.argv[3] if len(sys.argv)>3 else None)
    raise SystemExit

def subprocess_call(db,manifest,crash=None):
    arg=[sys.executable,str(HERE/'check.py'),str(db),str(manifest)]
    if crash:arg+=[crash]
    return subprocess.run(arg,capture_output=True,text=True,timeout=25)

with tempfile.TemporaryDirectory() as tmp:
    d=Path(tmp);db=d/'result.sqlite';init(db)
    manifests=[]
    for i,src in enumerate(SOURCES,1):
        p=d/f'qa-match-{i}.json';p.write_bytes(src.read_bytes());manifests.append(p)
    bad=json.loads(manifests[0].read_text());bad['finalHP']=10
    try:seal(db,'qa-invalid',bad)
    except ValueError:pass
    else:raise AssertionError('non-terminal battle accepted')
    assert read(db,'qa-invalid') is None
    negative=json.loads(manifests[0].read_text());negative['tally']['bySeat'][0]=-1
    try:seal(db,'qa-negative',negative)
    except ValueError:pass
    else:raise AssertionError('negative damage accepted')
    for p in manifests:
        calls=12 if p==manifests[0] else 4
        with cf.ThreadPoolExecutor(max_workers=calls) as pool:
            attempts=list(pool.map(lambda _:subprocess_call(db,p),range(calls)))
        assert all(a.returncode==0 for a in attempts),[(a.returncode,a.stderr) for a in attempts]
        replies=[json.loads(a.stdout) for a in attempts]
        assert sum(r['status']=='created' for r in replies)==1,replies
        assert all(r['receipt']==replies[0]['receipt'] for r in replies)
    original=read(db,manifests[0].stem)
    conflict=json.loads(manifests[1].read_text())
    assert seal(db,manifests[0].stem,conflict)['status']=='conflict'
    assert read(db,manifests[0].stem)==original
    interrupted=d/'qa-aborted.json';interrupted.write_bytes(manifests[2].read_bytes())
    failed=subprocess_call(db,interrupted,crash="before")
    assert failed.returncode==93,failed.stderr
    assert read(db,interrupted.stem) is None
    with sqlite3.connect(db) as con:
        assert con.execute("SELECT count(*) FROM seat_receipts WHERE match_id=?",(interrupted.stem,)).fetchone()[0]==0
    recovered=subprocess_call(db,interrupted)
    assert recovered.returncode==0 and json.loads(recovered.stdout)['status']=='created'
    no_ack=d/'qa-no-ack.json';no_ack.write_bytes(manifests[0].read_bytes())
    died=subprocess_call(db,no_ack,crash="after")
    assert died.returncode==94 and not died.stdout
    retry=subprocess_call(db,no_ack)
    assert retry.returncode==0 and json.loads(retry.stdout)['status']=='existing'
    assert json.loads(retry.stdout)['receipt']==read(db,no_ack.stem)
    with sqlite3.connect(db) as con:
        assert con.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        assert con.execute('SELECT count(*) FROM results').fetchone()[0]==5
        assert con.execute('SELECT count(*) FROM seat_receipts').fetchone()[0]==20
        for p in [*manifests,interrupted,no_ack]:
            stored=read(db,p.stem)['seats']
            assert con.execute('SELECT seat,team,damage FROM seat_receipts WHERE match_id=? ORDER BY seat',(p.stem,)).fetchall()==[(r['seat'],r['team'],r['damage']) for r in stored]
        assert con.execute("SELECT count(*) FROM sqlite_master WHERE name LIKE '%reward%' OR name LIKE '%wallet%'").fetchone()[0]==0
    print(json.dumps(dict(engineRecords=3,parallelRequests=[12,4,4],onePerMatch=True,fourSeatsPerMatch=True,
                          collisionRefused=True,crashedBeforeCommit=True,reopenedAndRecovered=True,
                          lostReplyAfterCommitNoDuplicate=True,totalMatches=5,totalSeatReceipts=20,actualRewards=0)))
