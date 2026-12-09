#!/usr/bin/env python3
import concurrent.futures as cf
import json, os, sqlite3, subprocess, sys, tempfile
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'kolosus-result-store'))
from receipt import init, seal
assert (here/'guard.py').exists(),'no one-batch grant guard for a committed match'
from guard import prepare, write_test_batch

def run_worker():
    db,match,done=sys.argv[1:4]
    def crash():
        if done=='crash': os._exit(91)
    r=write_test_batch(db,match,'boss_defeated:7',[1,3],post_rows=crash)
    if done=='no-reply':os._exit(92)
    print(json.dumps(r))

if len(sys.argv)>1:
    run_worker()
    raise SystemExit

def worker(db,match,mode='normal'):
    return subprocess.run([sys.executable,str(here/'check.py'),str(db),match,mode],capture_output=True,text=True,timeout=20)

evidence=json.loads((here.parent/'kolosus-result-flow'/'740'/'coverage.json').read_text())
with tempfile.TemporaryDirectory() as d:
    db=Path(d)/'qa.sqlite';init(db);prepare(db)
    assert write_test_batch(db,'qa-missing','boss_defeated:7',[1,3])=={'status':'no_match'}
    match='qa-grant-main';assert seal(db,match,evidence)['status']=='created'
    assert write_test_batch(db,match,'boss_defeated:999',[1,3])=={'status':'wrong_finish'}
    for selection in ([1,1],[0,2],[1,3,5],['1',3],[]):
        try: write_test_batch(db,match,'boss_defeated:7',selection)
        except ValueError:pass
        else: raise AssertionError(f'bad plan accepted: {selection}')
    with cf.ThreadPoolExecutor(max_workers=12) as pool:
        repeated=list(pool.map(lambda _:worker(db,match),range(12)))
    assert all(p.returncode==0 for p in repeated),[p.stderr for p in repeated]
    outcomes=[json.loads(p.stdout) for p in repeated]
    assert sum(x['status']=='created' for x in outcomes)==1
    assert all(x['seats']==[1,3] for x in outcomes)
    assert write_test_batch(db,match,'boss_defeated:7',[2,4])=={'status':'conflict'}
    assert write_test_batch(db,match,'boss_defeated:7',[3,1])=={'status':'existing','seats':[1,3]}
    for name,mode,code,expected in [('qa-grant-cut','crash',91,'created'),('qa-grant-ack','no-reply',92,'existing')]:
        assert seal(db,name,evidence)['status']=='created'
        assert worker(db,name,mode).returncode==code
        with sqlite3.connect(db) as con:
            before=con.execute('SELECT count(*) FROM qa_grant_marks WHERE match_id=?',(name,)).fetchone()[0]
            assert before==(0 if mode=='crash' else 2)
        recovered=worker(db,name)
        assert recovered.returncode==0 and json.loads(recovered.stdout)['status']==expected
    with sqlite3.connect(db) as con:
        assert con.execute('SELECT count(*) FROM qa_grant_batches').fetchone()==(3,)
        assert con.execute('SELECT count(*) FROM qa_grant_marks').fetchone()==(6,)
        assert con.execute('SELECT DISTINCT seat FROM qa_grant_marks ORDER BY seat').fetchall()==[(1,),(3,)]
        assert con.execute('PRAGMA integrity_check').fetchone()==('ok',)
    print(json.dumps({'parallelRetries':12,'oneBatchPerMatch':True,'selectedTestSeats':[1,3],'unselectedSeatsUnaffected':True,
                      'wrongFinishRejected':True,'conflictingPlanRejected':True,'rollbackAndLostReplyPassed':True,
                      'localTestMarks':6,'actualRewards':0}))
