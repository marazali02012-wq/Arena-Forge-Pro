"""Apply WK2 on the integrated FL3 a210e0a4 (3551ea5). QA only; reversible; never overwrites."""
import hashlib, json, subprocess, sys, pathlib
BASE = "a210e0a485a74e3f230c08a88f881e245df6d1a1797c2dc165330862dc6ef4b4"
OUT = "023539ce53d831a650799b993f8a554fa1a1c5b30c26d0b9216ddfd6937fd1c9"
src, dst = sys.argv[1], sys.argv[2]
raw = pathlib.Path(src).read_bytes()
if hashlib.sha256(raw).hexdigest() != BASE: sys.exit("unexpected base")
mod = str(pathlib.Path(__file__).with_name("wk2-walk.cjs"))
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
