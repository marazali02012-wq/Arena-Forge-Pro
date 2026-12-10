"""Judge existing raw match evidence without replaying or editing any match."""
import json,sys
from pathlib import Path
for path in sys.argv[1:]:
 d=json.loads(Path(path).read_text())
 assert d["sha256"]=="205362b2842ffef77a902a3356b0f8d413528ff30bb37c373d4b4268ed7e1ddc"
 for r in d["rows"]:
    assert not r["errors"] and r["drags"]>0 and len(r["results"])==1
    v=r["results"][0]; a,b=r["after"],r["before"]
    assert v["kind"]=="secret" and v["mode"]=="duel" and r["reopen"]==[a,a]
    assert a["raid"]["darkWins"]==b["raid"]["darkWins"]
    outcome=v["v"]
    assert outcome in ("win","loss")
    iswin=outcome=="win"
    assert a["ledger"]["wins"]-b["ledger"]["wins"]==iswin
    assert a["ledger"]["losses"]-b["ledger"]["losses"]==(not iswin)
    assert a["ledger"]["tokens"]-b["ledger"]["tokens"]==iswin
    assert len(a["ledger"]["history"])-len(b["ledger"]["history"])==1
    assert a["raid"]["level"]-b["raid"]["level"]==iswin
    assert a["coins"]-b["coins"]==(550 if iswin else 375)==v["gain"]["credits"]
    assert a["cups"]-b["cups"]==(32 if iswin else -10)==v["gain"]["cups"]
    print(r["width"],outcome,v["sec"],r["drags"],b["coins"],a["coins"],b["cups"],a["cups"],a["ledger"]["tokens"],flush=True)
