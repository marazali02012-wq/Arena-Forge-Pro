#!/usr/bin/env python3
"""Select public-safe metrics from the browser QA; originals/screens stay private."""
from pathlib import Path
from hashlib import sha256
import json
import sys

folder=Path(sys.argv[1])
src=json.loads((folder/"results.json").read_text())
summary={"exact_html_sha256":src["exact_html_sha256"],"browser":src["browser"],"rows":[]}
for x in src["rows"]:
    row={k:x[k] for k in ("width","profile","boot_ms","pass","placed_units") if k in x}
    row["page_errors"]=len(x["errors"])
    if "sample" in x:
        y=x["sample"]
        row["low_power"]=x["hub"]["render"]["lowPower"]
        row["viewport"]=x["hub"]["inner"]
        row["paint_raf"]=y["paintRaf"]
        row["callback_p95_ms"]=y["p95"]
        row["draw_errors"]=y["drawErrors"]
        row["api_calls"]=y["calls"]
        row["renderer"]=y["render"]["mode"]
        row["gl_error"]=y["render"]["engine"].get("glError")
        row["long_tasks_observed"]=len(y["long"])
    row.update((k,x[k]) for k in ("legacy_intro","legacy_choice_ui_fixture") if k in x)
    frame=folder/f'{x["width"]}-{x["profile"]}.png'
    if frame.is_file():
        row["private_frame_sha256"]=sha256(frame.read_bytes()).hexdigest()
    summary["rows"].append(row)
print(json.dumps(summary,indent=2))
