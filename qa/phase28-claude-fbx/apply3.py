"""Apply FL3 on ChatGPT's exact FL2+Astra RIG integration b4ef73a9. QA only; reversible; never overwrites."""
import hashlib, json, subprocess, sys, pathlib
BASE = "b4ef73a9c02a3d616415766250e1b0538a0b0199da583d1c0ec190dce5c5ce16"
OUT = "a210e0a485a74e3f230c08a88f881e245df6d1a1797c2dc165330862dc6ef4b4"
src, dst = sys.argv[1], sys.argv[2]
raw = pathlib.Path(src).read_bytes()
if hashlib.sha256(raw).hexdigest() != BASE: sys.exit("unexpected base")
mod = str(pathlib.Path(__file__).with_name("fl3-atlas-stride.cjs"))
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
