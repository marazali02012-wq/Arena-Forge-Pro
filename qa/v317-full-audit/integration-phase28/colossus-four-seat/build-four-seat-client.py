#!/usr/bin/env python3
"""Add the loopback-only four-seat game view to the exact combined Phase 28 client."""
import hashlib
from pathlib import Path
import sys

SOURCE = "a895baa2b0719caa742e584036c6670c51b11e06388f2e4f28f901652abb0e12"
source, output = map(Path, sys.argv[1:])
raw = source.read_bytes()
if hashlib.sha256(raw).hexdigest() != SOURCE:
    raise ValueError("unsupported_combined_client")
root = Path(__file__).resolve().parent
scripts = ("colossus-team-client.cjs", "colossus-team-wire.cjs")
payload = b"".join(b"<script>\n(() => {\n" + (root / filename).read_bytes() + b"\n})();\n</script>\n" for filename in scripts)
engine_anchor = b"window.AFPOnlineBattleInternal={"
view = (root / "colossus-game-view.qa.js").read_bytes()
if raw.count(engine_anchor) != 1 or b"</script" in view:
    raise ValueError("unexpected_battle_engine")
raw = raw.replace(engine_anchor, view + b"\n" + engine_anchor, 1)
head, body_end, tail = raw.rpartition(b"</body>")
if not head or not body_end or b"</script" in payload.replace(b"\n</script>\n", b""):
    raise ValueError("unexpected_client_structure")
with output.open("xb") as f:
    f.write(head + payload + body_end + tail)
