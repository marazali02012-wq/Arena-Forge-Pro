import copy
import hashlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from contextlib import closing
from concurrent.futures import ThreadPoolExecutor
from receipt import init, seal, read, normalize

def sample():
    return dict(finalHP=0,views=4,sha256='a'*64,finish=dict(kind='boss_defeated',atRevision=8,eventId='boss_defeated:8'),tally=dict(bySeat=[10,20,30,40],unattributed=0,total=100,A=40,B=60),bossBefore=dict(hp=100),heals=[])

class Edge(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.db=Path(self.tmp.name)/'qa.sqlite';init(self.db)
    def test_replay_numeric_encoding(self):
        a=sample();b=copy.deepcopy(a)
        b['tally']={k:([float(x) for x in v] if isinstance(v,list) else float(v)) for k,v in b['tally'].items()};b['bossBefore']['hp']=100.0
        first=seal(self.db,'qa-one',a);second=seal(self.db,'qa-one',b)
        self.assertEqual(first['status'],'created');self.assertEqual(second['status'],'existing');self.assertEqual(first['receipt'],second['receipt'])
    def test_invalid_no_writes(self):
        for key,value in [('bossBefore',None),('bossBefore',[]),('bossBefore',{'hp':10**400}),('views',4.0)]:
            with self.subTest(key=key,value=str(value)[:30]):
                a=sample();a[key]=value
                with self.assertRaises(ValueError):seal(self.db,'qa-bad',a)
                self.assertIsNone(read(self.db,'qa-bad'))
    def test_mixed_retries_atomic(self):
        def submit(i):
            a=sample()
            if i%2:a['tally']['bySeat']=[10.0,20.0,30.0,40.0]
            return seal(self.db,'qa-race',a)['status']
        with ThreadPoolExecutor(max_workers=12) as pool:r=list(pool.map(submit,range(24)))
        self.assertEqual(r.count('created'),1);self.assertEqual(r.count('existing'),23)
        with closing(sqlite3.connect(self.db)) as con, con:
            self.assertEqual(con.execute('select count(*) from seat_receipts').fetchone()[0],4)
    def test_real_conflict(self):
        a=sample();b=sample();b['tally'].update(bySeat=[11,20,29,40]);seal(self.db,'qa-conflict',a)
        self.assertEqual(seal(self.db,'qa-conflict',b)['status'],'conflict');self.assertEqual(read(self.db,'qa-conflict'),normalize('qa-conflict',a))
    def test_legacy_digest_replay(self):
        a=sample();receipt=normalize('qa-old',a);receipt['boss_initial_hp']=100.0;receipt['seats'][0]['damage']=10.0
        body=json.dumps(receipt,sort_keys=True,separators=(',',':'));digest=hashlib.sha256(body.encode()).hexdigest()
        with closing(sqlite3.connect(self.db)) as con, con:
            con.execute('INSERT INTO results VALUES (?,?,?)',('qa-old',digest,body))
            con.executemany('INSERT INTO seat_receipts VALUES (?,?,?,?)',[('qa-old',r['seat'],r['team'],r['damage']) for r in receipt['seats']])
        self.assertEqual(seal(self.db,'qa-old',a),{'status':'existing','receipt':receipt})
    def test_invalid_nonfinite(self):
        for v in (float('nan'),float('inf'),True,-1):
            a=sample();a['tally']['bySeat'][0]=v
            with self.assertRaises(ValueError):seal(self.db,'qa-bad',a)
    def test_corrupt_stored_digest_not_accepted(self):
        a=sample();seal(self.db,'qa-corrupt',a)
        with closing(sqlite3.connect(self.db)) as con, con:con.execute('update results set digest=? where match_id=?',('0'*64,'qa-corrupt'))
        self.assertEqual(seal(self.db,'qa-corrupt',a)['status'],'conflict')

    def test_partial_or_changed_seats_rejected(self):
        for statement in ('DELETE FROM seat_receipts WHERE seat=4','UPDATE seat_receipts SET damage=999 WHERE seat=2'):
            with self.subTest(statement=statement):
                match='qa-seat-'+str(len(statement));a=sample();seal(self.db,match,a)
                with closing(sqlite3.connect(self.db)) as con, con:con.execute(statement+' AND match_id=?',(match,))
                self.assertEqual(seal(self.db,match,a)['status'],'conflict')
                with self.assertRaises(ValueError):read(self.db,match)
    def test_read_corrupt_digest(self):
        a=sample();seal(self.db,'qa-bad-read',a)
        with closing(sqlite3.connect(self.db)) as con, con:con.execute('UPDATE results SET digest=? WHERE match_id=?',('0'*64,'qa-bad-read'))
        with self.assertRaises(ValueError):read(self.db,'qa-bad-read')

if __name__=='__main__':unittest.main(verbosity=2)
