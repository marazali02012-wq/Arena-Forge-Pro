"""Local QA marker writer, not an account award or an economy decision."""
import json
import re
from contextlib import closing
from receipt import connect

SCHEMA = """
CREATE TABLE IF NOT EXISTS qa_grant_batches (
  match_id TEXT PRIMARY KEY REFERENCES results(match_id),
  event_id TEXT NOT NULL,
  selection TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS qa_grant_marks (
  match_id TEXT NOT NULL REFERENCES qa_grant_batches(match_id),
  seat INTEGER NOT NULL,
  PRIMARY KEY(match_id,seat),
  FOREIGN KEY(match_id,seat) REFERENCES seat_receipts(match_id,seat)
);
"""

def prepare(path):
    with closing(connect(path)) as con:
        con.executescript(SCHEMA)

def write_test_batch(path, match_id, event_id, seats, *, post_rows=None):
    """Marks explicitly selected fixture seats only; contains no rule for selecting winners."""
    if not isinstance(match_id,str) or not re.fullmatch(r'qa-[a-z0-9-]{1,64}',match_id):
        raise ValueError('QA matches only')
    if not isinstance(event_id,str) or not re.fullmatch(r'boss_defeated:[1-9][0-9]{0,9}',event_id):
        raise ValueError('invalid event')
    if not isinstance(seats,(tuple,list)) or not 1<=len(seats)<=4 or any(type(i) is not int or not 1<=i<=4 for i in seats) or len(set(seats))!=len(seats):
        raise ValueError('invalid test seats')
    target=sorted(seats)
    encoded=json.dumps(target,separators=(',',':'))
    with closing(connect(path)) as con,con:
        con.execute('BEGIN IMMEDIATE')
        result=con.execute('SELECT finish_json FROM results WHERE match_id=?',(match_id,)).fetchone()
        if not result:return {'status':'no_match'}
        if json.loads(result[0])['event_id']!=event_id:return {'status':'wrong_finish'}
        saved=con.execute('SELECT selection FROM qa_grant_batches WHERE match_id=?',(match_id,)).fetchone()
        if saved:
            return {'status':'existing','seats':target} if saved[0]==encoded else {'status':'conflict'}
        permitted={row[0] for row in con.execute('SELECT seat FROM seat_receipts WHERE match_id=?',(match_id,))}
        if permitted!={1,2,3,4}:return {'status':'incomplete_result'}
        con.execute('INSERT INTO qa_grant_batches VALUES (?,?,?)',(match_id,event_id,encoded))
        con.executemany('INSERT INTO qa_grant_marks VALUES (?,?)',[(match_id,i) for i in target])
        if post_rows:post_rows()
        return {'status':'created','seats':target}
