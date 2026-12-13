"""Apply FL2 (FL1 superset) on the exact combined 326 after Astra aa5259e. QA only; reversible; never overwrites."""
import hashlib, json, subprocess, sys, pathlib
BASE = "3983bbafaa295721fc36d684b2c75bcd771d699428b01379f1e90356453da476"  # 3becfe97 + Astra aa5259e
OUT = "e2a4f9d9b2db7073decd65f56bf0ad6d7f53b9befb2f855b6b82f8145e77aaa5"
src, dst = sys.argv[1], sys.argv[2]
raw = pathlib.Path(src).read_bytes()
if hashlib.sha256(raw).hexdigest() != BASE: sys.exit("unexpected base")
mod = str(pathlib.Path(__file__).with_name("fl2-atlas-footlock.cjs"))
edits = json.loads(subprocess.check_output(["node", "-e", f"process.stdout.write(JSON.stringify(require({json.dumps(mod)}).edits))"]))
s = raw.decode("utf8")
for old, new in edits:
    if s.count(old) != 1 or new in s: sys.exit("anchor: " + old[:60])
    s = s.replace(old, new)
r = s
for old, new in reversed(edits): r = r.replace(new, old)
if r.encode() != raw: sys.exit("reverse mismatch")
if hashlib.sha256(s.encode()).hexdigest() != OUT: sys.exit("unexpected output")
with open(dst, "xb") as f: f.write(s.encode())
print(OUT)
