#!/usr/bin/env python3
"""M08/R1 isolated visual candidate; explicitly invoked, never loads private art."""
import argparse
import hashlib
import json
import mmap
from pathlib import Path

ANCESTOR = "3a0e1b150a166fd39b2d395ad2244480c2a2ff431bc8a94b723c862875e5ed6c"
ANCESTOR_CANDIDATE = "0ea34937c9705544e1bc13167d3747b5b9ae874969be4a83e87b7ee43832a575"
COMBINED_UNTESTED = "bb5644046840fb34c8e6b80e56da323f2a600efae54ccd616020b8229d93eef9"
BASES = {ANCESTOR, COMBINED_UNTESTED}
BODY_SHA = "dffd643fdbe248822e67fa2e3e86e602b4cea52ae5d9d51b824691f6b064d8ad"
BEFORE_SHA = "c4cde3c089b849c1fe149b6834fee1990bbc451b0e9c11d379d9d1709f5c372d"
AFTER_SHA = "7c6a1c3844ea4bd4c92d5cb1776fa10e863c896745245a382a65510893d4f006"
BODY_LEN, BLOCK_BEFORE, BLOCK_AFTER, LEAD = 1913, 179, 295, 1506
# Authored insertion only. Existing native call and paint instructions stay in the user's HTML.
A = b"    const absorb=t.absorb||0,ice=t._af264Ice||0;"
B = b"const dealt="
C = b"if(dealt>0||(t.absorb||0)<absorb||(t._af264Ice||0)<ice)"

def demand(ok, message):
    if not ok:
        raise ValueError(message)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def transform(block, reverse):
    lines = block.split(b"\n")
    if reverse:
        demand(sha(block) == AFTER_SHA and len(lines) == 4 and lines[0] == A and
               lines[1][4:].startswith(B) and lines[3][4:].startswith(C), "candidate region mismatch")
        recovered = b"\n".join([lines[1][:4] + lines[1][4+len(B):], lines[2],
                                lines[3][:4] + lines[3][4+len(C):]])
        demand(sha(recovered) == BEFORE_SHA, "inverse region mismatch")
        return recovered
    demand(sha(block) == BEFORE_SHA and len(lines) == 3, "original region mismatch")
    patched = b"\n".join([A, lines[0][:4] + B + lines[0][4:], lines[1],
                           lines[2][:4] + C + lines[2][4:]])
    demand(transform(patched, True) == block, "inverse region readback")
    return patched

def locate(buf, reverse):
    size, digest = (BLOCK_AFTER, AFTER_SHA) if reverse else (BLOCK_BEFORE, BEFORE_SHA)
    offset, found = 0, None
    # All exact block candidates begin/end at a line boundary. No source snippets are embedded.
    while offset >= 0:
        end = offset + size
        if end < len(buf) and buf[end] == 10 and sha(buf[offset:end]) == digest:
            demand(found is None, "nonunique installation point")
            found = offset
        new = buf.find(b"\n", offset)
        offset = new + 1 if new >= 0 else -1
    demand(found is not None and found >= LEAD and found < len(buf)-size, "verified block missing")
    return found, size

def chunks(buf, start, end, replacement):
    for i in range(0, start, 1048576):
        yield buf[i:min(i+1048576,start)]
    yield replacement
    for i in range(end, len(buf), 1048576):
        yield buf[i:min(i+1048576,len(buf))]

def digest_chunks(ch):
    h = hashlib.sha256()
    for part in ch:
        h.update(part)
    return h.hexdigest()

def inspect(path, reverse=False, output=None, accept_sha=None):
    with path.open("rb") as source:
        actual = hashlib.file_digest(source, "sha256").hexdigest()
        if not reverse:
            demand(actual in BASES, "unverified source HTML")
        with mmap.mmap(source.fileno(), 0, access=mmap.ACCESS_READ) as buf:
            o, size = locate(buf, reverse)
            old = buf[o:o+size]
            new = transform(old, reverse)
            prevlen = BODY_LEN + (BLOCK_AFTER - BLOCK_BEFORE if reverse else 0)
            body = buf[o-LEAD:o] + (new if reverse else old) + buf[o+size:o-LEAD+prevlen]
            demand(sha(body) == BODY_SHA, "wrong containing M08 definition")
            out = digest_chunks(chunks(buf, o, o+size, new))
            demand(digest_chunks(chunks(buf, o, o+size, old)) == actual, "source rollback readback")
            if reverse:
                demand(out in BASES, "inverse did not match pinned base")
            elif actual == ANCESTOR:
                demand(out == ANCESTOR_CANDIDATE, "authenticated candidate mismatch")
            info = {"source_sha256": actual, "result_sha256": out, "source_offset": o,
                    "delta_bytes": len(new)-len(old), "rollback_exact": True, "wrote_html": False,
                    "status": "3a0e source verified; combined bb564 prospective/native not accepted"}
            if output is not None:
                demand(accept_sha == out, "out requires exact independently accepted result hash")
                with output.open("xb") as stream:
                    for part in chunks(buf, o, o+size, new):
                        stream.write(part)
                with output.open("rb") as written:
                    demand(hashlib.file_digest(written,"sha256").hexdigest() == out, "output checksum mismatch")
                info["wrote_html"] = True
            return info

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("input", type=Path)
    cli.add_argument("--reverse", action="store_true")
    cli.add_argument("--out", type=Path)
    cli.add_argument("--accept-sha")
    a = cli.parse_args()
    print(json.dumps(inspect(a.input,a.reverse,a.out,a.accept_sha),indent=2))

if __name__ == "__main__":
    main()
