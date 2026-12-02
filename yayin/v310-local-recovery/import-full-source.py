"""Rebuild exact V310 source from two verified upload parts; run from repo root."""
from pathlib import Path
import hashlib, io, zipfile
folder = Path(__file__).resolve().parent
root = folder.parents[1]
def check(data, expected):
    actual = hashlib.sha256(data).hexdigest()
    if actual != expected:
        raise ValueError(f"SHA256 mismatch: {actual} != {expected}")
    return data
a = check((folder / "V310-source.zip.part01").read_bytes(), "d3bdec3267bd4a05aa77d298a091660f9737ff5d0e757317fc3cf3c34ab144f0")
b = check((folder / "V310-source.zip.part02").read_bytes(), "32a234d42f46e4f44097156fe5a05d26854e48bfe55712fd499d3e3179be3dfc")
data = check(a+b, "17de38044270ed8c480a4deedbe545b101c146c5f02403211eda530744268da4")
with zipfile.ZipFile(io.BytesIO(data)) as z:
    if z.namelist() != ["index.html"] or z.testzip() is not None:
        raise ValueError("Unexpected or damaged ZIP")
    html = check(z.read("index.html"), "e36a3a2f0f3ef1cd61ee77fb4e55a0458fdb5247f5bc44881b366cec51a03be2")
out = root / "v310-source" / "index.html"
out.parent.mkdir(parents=True, exist_ok=True)
if out.exists() and out.read_bytes() != html:
    raise FileExistsError(f"Refusing to overwrite modified source: {out}")
out.write_bytes(html)
print(f"Verified exact V310 source: {out} ({len(html)} bytes)")
