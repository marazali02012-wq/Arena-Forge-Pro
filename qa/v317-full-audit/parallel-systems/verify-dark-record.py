"""Verify the distinct win/loss paths in saved exact-source results."""
import json,sys
from pathlib import Path
for name in sys.argv[1:]:
 d=json.loads(Path(name).read_text())
 assert d["sha256"]=="205362b2842ffef77a902a3356b0f8d413528ff30bb37c373d4b4268ed7e1ddc"
 for r in d["rows"]:
    assert not r["errors"] and r["drags"]>0 and len(r["results"])==1
    v=r["results"][0]; a,b=r["after"],r["before"]
    assert v["kind"]=="dark" and v["mode"]=="duel" and r["reopen"]==[a,a]
    outcome=v["v"]; assert outcome in ("win","loss")
    won=outcome=="win"
    assert a["raid"]["darkWins"]-b["raid"]["darkWins"]==won
    assert a["ledger"]["wins"]-b["ledger"]["wins"]==won
    assert a["ledger"]["losses"]-b["ledger"]["losses"]==(not won)
    assert a["ledger"]["tokens"]-b["ledger"]["tokens"]==2*won
    assert len(a["ledger"]["history"])-len(b["ledger"]["history"])==1
    assert a["coins"]-b["coins"]==(550 if won else 375)==v["gain"]["credits"]
    assert a["cups"]-b["cups"]==(32 if won else -10)==v["gain"]["cups"]
    assert a["chests"]-b["chests"]==1
    print(r["width"],outcome,v["sec"],r["drags"],a["coins"],a["cups"],a["ledger"]["tokens"],flush=True)
