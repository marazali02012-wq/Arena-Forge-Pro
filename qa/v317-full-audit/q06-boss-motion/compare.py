import json
from pathlib import Path
base=Path(__file__).resolve().parent
a=json.loads((base/'final/results.json').read_text())
b=json.loads((base/'hit-truth/results.json').read_text())
assert a["sha"]=="920f72fba349517bcd3a05b316df27a75bfd439a63963397986788e96d02929c"
assert b["sha"]=="3d472ad5f2fcf6955e0eef09347b9f94d68bca3ab125042bd89613db85115b28"
assert a["errors"]==b["errors"]==[]
assert len(a["rows"])==len(b["rows"])==18
for ca,cb in zip(a['rows'],b['rows'],strict=True):
    assert ca==cb, (ca["width"], ca["start"]["mode"],[k for k in ca if ca[k]!=cb.get(k)])
    s=cb["start"]
    assert s["spawned"]==cb["expected"] and s["repeated"] is False and s["errors"]==0
    if not s["spawned"]: continue
    assert cb["drawBoss"] and cb["travel"]>.025 and (cb["walkPeak"]>.5 or len(cb["frames"])>1)
    assert cb["normal"] and all(h["loss"]>0 and h["dx"]<=h["range"] for h in cb["normal"])
    assert cb["special"] and all(h["loss"]>0 for h in cb["special"])
    assert len(cb["playerHit"])==1 and cb["playerHit"][0]["loss"]==s["hp"] and cb["after"]["hp"]==0
    if s["mode"] in ("colossus","echo","campaign"):
        assert len(cb["results"])==1 and cb["results"][0]["v"]=="win" and not cb["after"]["playing"]
    else:
        assert cb["results"]==[] and cb["after"]["playing"]
print("18/18 exact scenario equality; 12/12 boss triggers, locomotion, normal/special HP loss, real hit defeat and expected result; JS errors 0.")
