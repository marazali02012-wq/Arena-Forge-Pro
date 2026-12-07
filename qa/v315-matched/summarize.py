import json
import statistics
import sys
from pathlib import Path

root = Path(sys.argv[1])
rows = []
bad = []
for pair in range(1, 4):
    expected = {"base": [1110, 540], "candidate": [925, 450]}
    for variant, backing in expected.items():
        d = root / str(pair) / variant / "low"
        try:
            run = json.loads((d / "battle.json").read_text())
            beginning, end, s = (run[k] for k in ("started", "end", "summary"))
            assert beginning["seed"] == 51150 and beginning["trophies"] == beginning["battles"] == 0
            live = [x for x in run["samples"] if x["playing"] and x["ready"]]
            assert len(live) >= 3 and all(x["map"] == x["paintedMap"] == beginning["map"] for x in live)
            assert end["map"] == beginning["map"] or not end["playing"]
            assert s["screen"] == [740, 360] and s["canvas"] == backing and s["renderer"] == "2d"
            assert s["elapsed"] >= 7 and s["contacts"] >= 1 and s["deploys"] >= 2
            assert s["raf"]["n"] > 0 and not s["drawErrors"] and not s["engineErrors"] and not s["paused"]
            assert not run["errors"]
            assert (d / "android.pftrace").stat().st_size > 0
            rows.append({"pair": pair, "variant": variant, "map": beginning["map"],
                         "raf_max_ms": s["raf"]["max"], "raf_p95_ms": s["raf"]["p95"],
                         "draw_p95_ms": s["draw"]["p95"], "first_ms": s["firstGameDrawMs"],
                         "deploys": s["deploys"], "contacts": s["contacts"], "peak": s["peak"],
                         "elapsed": s["elapsed"], "end_inside_match": end["playing"]})
        except (OSError, KeyError, AssertionError, ValueError) as e:
            bad.append({"pair": pair, "variant": variant, "error": repr(e)})
maps = sorted({row["map"] for row in rows})
valid = len(rows) == 6 and len(maps) == 1 and not bad and not (root / "failed.txt").exists()
summary = {"valid": valid, "map": maps, "observations": rows, "errors": bad,
           "scope": "One API30 emulator; matched configuration, not frame-for-frame match parity or physical Android."}
if valid:
    summary["median_raf_max_ms"] = {v: statistics.median(r["raf_max_ms"] for r in rows if r["variant"] == v)
                                    for v in ("base", "candidate")}
    summary["worst_raf_gap_ms"] = {v: max(r["raf_max_ms"] for r in rows if r["variant"] == v)
                                   for v in ("base", "candidate")}
report = json.dumps(summary, indent=2) + "\n"
(root / "paired-summary.json").write_text(report)
print(report, end="")
sys.exit(0 if valid else 1)
