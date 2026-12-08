from pathlib import Path
import json
import sys

stock, candidate = (json.loads(Path(p).read_text()) for p in sys.argv[1:3])
assert stock["sha256"] == "6748de5e1b17395894f5b02b110afbc246711698b1e47d470aff9e03c4e0292c"
assert [r["width"] for r in stock["rows"]] == [740, 800]
assert [r["width"] for r in candidate["rows"]] == [740, 800]
report = []
for a, b in zip(stock["rows"], candidate["rows"]):
    assert not a["errors"] and not b["errors"]
    assert a["ticks"][0] != a["ticks"][1] and b["ticks"][0] != b["ticks"][1]
    assert a["controls"]["#matchTime"]["visibility"] == "hidden"
    assert b["controls"]["#matchTime"]["visibility"] == "visible"
    for key in ("#duelHeader", "#matchTime", ".duelTimerRow", ".afMeta", "#homeTowerScore", "#enemyTowerScore", "#gold", "#battleRoster", "#skill", "#skill2"):
        old, new = a["controls"][key], b["controls"][key]
        assert all(abs(old[k] - new[k]) < 0.1 for k in ("x", "y", "w", "h")), (key, old, new)
        assert new["x"] >= 0 and new["y"] >= 0 and new["x"] + new["w"] <= b["width"] and new["y"] + new["h"] <= 360, (key, new)
    report.append({"width": b["width"], "hidden_before":True,"visible_after":True,"ticks":b["ticks"],"unchanged_boxes":10,"script_errors":b["errors"]})
out={"stock_sha256":stock["sha256"],"candidate_sha256":candidate["sha256"],"rows":report}
print(json.dumps(out,indent=2))
