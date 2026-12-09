"""Local QA-only settlement ledger. No account, balance, or reward side effect."""
import hashlib
import json
import math
import re
import sqlite3
from contextlib import closing

SCHEMA = """
CREATE TABLE IF NOT EXISTS results (
  match_id TEXT PRIMARY KEY NOT NULL,
  digest TEXT NOT NULL,
  finish_json TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS seat_receipts (
  match_id TEXT NOT NULL REFERENCES results(match_id),
  seat INTEGER NOT NULL CHECK(seat BETWEEN 1 AND 4),
  team TEXT NOT NULL CHECK(team = CASE WHEN seat IN (1,3) THEN 'A' ELSE 'B' END),
  damage REAL NOT NULL CHECK(damage >= 0),
  PRIMARY KEY(match_id,seat)
);
"""

def connect(path):
    con = sqlite3.connect(path, timeout=15)
    con.execute("PRAGMA foreign_keys=ON")
    return con

def init(path):
    with closing(connect(path)) as con:
        con.execute("PRAGMA journal_mode=WAL")
        con.executescript(SCHEMA)

def number(x):
    return type(x) in (int, float) and 0 <= x <= 10_000_000 and math.isfinite(x)

def same(a, b):
    return math.isclose(a, b, rel_tol=0, abs_tol=1e-7)

def normalize(match_id, raw):
    if not isinstance(match_id,str) or not re.fullmatch(r"qa-[a-z0-9-]{1,64}",match_id):
        raise ValueError("invalid QA match")
    if not isinstance(raw,dict) or type(raw.get("finalHP")) is not int or raw["finalHP"]!=0 or type(raw.get("views")) is not int or raw["views"]!=4:
        raise ValueError("boss defeat from four-seat fixture required")
    sha=raw.get("sha256")
    if not isinstance(sha,str) or not re.fullmatch(r"[a-f0-9]{64}",sha):
        raise ValueError("invalid engine digest")
    f=raw.get("finish")
    if not isinstance(f,dict) or f.get("kind")!="boss_defeated" or type(f.get("atRevision")) is not int:
        raise ValueError("invalid finish")
    rev=f["atRevision"]
    if not 0<rev<=2**31-1 or f.get("eventId")!=f"boss_defeated:{rev}":
        raise ValueError("inconsistent event identity")
    t=raw.get("tally")
    if not isinstance(t,dict) or not isinstance(t.get("bySeat"),list) or len(t["bySeat"])!=4:
        raise ValueError("invalid damage evidence")
    by=t["bySeat"]
    unknown=t.get("unattributed")
    if not all(number(x) for x in [*by,unknown,t.get("total"),t.get("A"),t.get("B")]):
        raise ValueError("invalid damage value")
    a,b=by[0]+by[2],by[1]+by[3]
    if not (same(a,t["A"]) and same(b,t["B"]) and same(a+b+unknown,t["total"])):
        raise ValueError("damage totals do not reconcile")
    boss=raw.get("bossBefore")
    if not isinstance(boss,dict):
        raise ValueError("invalid boss HP evidence")
    initial=boss.get("hp")
    heals=raw.get("heals",[])
    if not number(initial) or initial<=0 or not isinstance(heals,list) or any(not isinstance(h,dict) or not number(h.get("amount")) for h in heals):
        raise ValueError("invalid boss HP evidence")
    recovered=sum(h["amount"] for h in heals)
    if not same(initial+recovered,t["total"]):
        raise ValueError("damage vs boss HP mismatch")
    return {"match":match_id,"event_id":f["eventId"],"revision":rev,"engine_sha256":sha,
            "boss_initial_hp":initial,"boss_healed":recovered,"unattributed":unknown,"team_damage":{"A":a,"B":b},
            "seats":[{"seat":i,"team":"A" if i%2 else "B","damage":v} for i,v in enumerate(by,1)]}

def canonical_json(value):
    # Integral floats and integers represent the same JSON numeric value.
    def stable(v):
        if type(v) is float and v.is_integer():
            return int(v)
        if isinstance(v,list):
            return [stable(x) for x in v]
        if isinstance(v,dict):
            return {k:stable(x) for k,x in v.items()}
        return v
    return json.dumps(stable(value),sort_keys=True,separators=(",",":"),allow_nan=False)

def verify_stored(con, match_id, previous):
    digest, body = previous
    try:
        if hashlib.sha256(body.encode()).hexdigest()!=digest:
            raise ValueError("result digest mismatch")
        stored=json.loads(body)
        seats=stored["seats"]
        if stored["match"]!=match_id or len(seats)!=4:
            raise ValueError("result identity or seat count mismatch")
        expected=[(i,"A" if i%2 else "B",r["damage"]) for i,r in enumerate(seats,1)]
        if any(type(r["seat"]) is not int or r["seat"]!=i or r["team"]!=team or not number(damage)
               for r,(i,team,damage) in zip(seats,expected)):
            raise ValueError("invalid receipt seats")
        actual=con.execute("SELECT seat,team,damage FROM seat_receipts WHERE match_id=? ORDER BY seat",(match_id,)).fetchall()
        if actual!=expected:
            raise ValueError("seat rows do not match result")
        return stored
    except (ValueError,TypeError,OverflowError,KeyError,AttributeError) as exc:
        raise ValueError("invalid stored QA result") from exc

def seal(path, match_id, raw, *, post_insert=None):
    receipt=normalize(match_id,raw)
    canonical=canonical_json(receipt)
    digest=hashlib.sha256(canonical.encode()).hexdigest()
    with closing(connect(path)) as con, con:
        con.execute("BEGIN IMMEDIATE")
        previous=con.execute("SELECT digest,finish_json FROM results WHERE match_id=?",(match_id,)).fetchone()
        if previous:
            # Verify stored bytes and all seat rows before accepting a retry.
            try:
                stored=verify_stored(con,match_id,previous)
                if canonical_json(stored)!=canonical:
                    return {"status":"conflict"}
            except (ValueError,TypeError,OverflowError):
                return {"status":"conflict"}
            return {"status":"existing","receipt":stored}
        con.execute("INSERT INTO results VALUES (?,?,?)",(match_id,digest,canonical))
        con.executemany("INSERT INTO seat_receipts VALUES (?,?,?,?)",
                        [(match_id,r["seat"],r["team"],r["damage"]) for r in receipt["seats"]])
        if post_insert:post_insert()
        return {"status":"created","receipt":receipt}

def read(path, match_id):
    with closing(connect(path)) as con:
        # Read the receipt and its seats from the same SQLite snapshot.
        con.execute("BEGIN")
        row=con.execute("SELECT digest,finish_json FROM results WHERE match_id=?",(match_id,)).fetchone()
        return verify_stored(con,match_id,row) if row else None
