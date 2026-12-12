#!/usr/bin/env python3
"""Apply or reverse the exact M37-only painter guard on a private local HTML.
Detached Canvas only: 12 positive and 24 unchanged controls. Native candidate
Sefer101/physical-device acceptance pending. Never points to a live build.
Usage: python3 m37_exact_delta.py {apply,revert} INPUT OUTPUT
"""
import argparse
import hashlib
from pathlib import Path

STOCK = "bb5644046840fb34c8e6b80e56da323f2a600efae54ccd616020b8229d93eef9"
PATCHED = "9e2be5da6cf5d95153d388dbc7adbaad1adf41a627d2daef4d11c5deb3312b38"
POS = 91878161
SPAN = 86
SPLIT = POS + 84
BASE_SIZE = 116057809
OLD_SPAN = "ab613c7ed504387efa76afb088c8e5cf8622c0b299076667599fb41336b4cce1"
NEW_SPAN = "079101a5116defbc18a47a0184fb9c027f1aa2e131dea8a3166eee1499ff9384"
ADD = b'k==="ability_burst"?function(f,p){if(f.card==="afn_el_arabali_topcu")return draw(f,p);}:'
ADD_SHA = "235f4fc2d90254ffe33f2d68821038315056ab1615b00a1dfc1cdcbbe02fbc82"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def transform(data, undo=False):
    if len(ADD) != 88 or sha(ADD) != ADD_SHA:
        raise ValueError("Unexpected delta bytes")
    before, after = ((PATCHED, STOCK) if undo else (STOCK, PATCHED))
    old, new = ((NEW_SPAN, OLD_SPAN) if undo else (OLD_SPAN, NEW_SPAN))
    size = BASE_SIZE + (len(ADD) if undo else 0)
    span = SPAN + (len(ADD) if undo else 0)
    if len(data) != size or sha(data) != before or sha(data[POS:POS+span]) != old:
        raise ValueError("Input is not the exact pinned variant")
    if undo and data[SPLIT:SPLIT+len(ADD)] != ADD:
        raise ValueError("Cannot reverse: inserted guard does not match")
    result = (data[:SPLIT] + data[SPLIT+len(ADD):] if undo
              else data[:SPLIT] + ADD + data[SPLIT:])
    if sha(result) != after or sha(result[POS:POS+2*SPAN+len(ADD)-span]) != new:
        raise ValueError("Output does not match the pinned variant")
    return result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("operation", choices=("apply", "revert"))
    cli.add_argument("source", type=Path)
    cli.add_argument("output", type=Path)
    args = cli.parse_args()
    result = transform(args.source.read_bytes(), undo=args.operation == "revert")
    with args.output.open("xb") as out:
        out.write(result)
    print(sha(result))


if __name__ == "__main__":
    main()
