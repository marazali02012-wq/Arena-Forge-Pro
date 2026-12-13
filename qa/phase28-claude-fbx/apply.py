"""Apply FL1 on the exact combined 326 after Astra aa5259e. QA only; reversible; never overwrites."""
import hashlib, json, subprocess, sys, pathlib
BASE = "3983bbafaa295721fc36d684b2c75bcd771d699428b01379f1e90356453da476"  # 3becfe97 + Astra aa5259e
OUT = "fa799c03aea5da5a83cebd4b440132703c91fd6977a23e246771e10f820c80dc"
src, dst = sys.argv[1], sys.argv[2]
raw = pathlib.Path(src).read_bytes()
if hashlib.sha256(raw).hexdigest() != BASE: sys.exit("unexpected base")
mod = str(pathlib.Path(__file__).with_name("fl1-atlas-footlock.cjs"))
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
