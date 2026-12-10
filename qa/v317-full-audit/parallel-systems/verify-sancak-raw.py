"""Read native timer samples: guest can have a local session object."""
import json,sys
from pathlib import Path
for arg in sys.argv[1:]:
 d=json.loads(Path(arg).read_text())
 assert d["sha256"]=="205362b2842ffef77a902a3356b0f8d413528ff30bb37c373d4b4268ed7e1ddc"
 for r in d["rows"]:
    s=r["sample"]; m=s["milestones"]
    assert s["initial"]["guest"] and s["result"]["queued"] is True
    q=next(x for x in m if x["stage"]=="queue")
    f=next(x for x in m if x["stage"]=="matched")
    b=next(x for x in m if x["running"])
    assert q["remaining"]==10 and 9800<=f["ms"]<=11500 and 13000<=b["ms"]<=18000
    assert b["localOpponent"] and s["mode"]=="flag"
    assert not any(x["realPvP"] or x["room"] for x in m) and not r["blocked_ws"] and not r["errors"]
    assert r["battle"]["playing"] and r["battle"]["enemyUnits"]>=1 and len(r["battle"]["lanes"])==3
    print(r["width"],f["ms"],b["ms"],s["initial"]["hasSession"],r["battle"]["enemyUnits"])
