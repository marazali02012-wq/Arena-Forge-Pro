#!/usr/bin/env python3
"""Build a Phase 28 candidate with explicit simulation ordering and a read-only draw order."""
import argparse
import hashlib
from pathlib import Path

BASE = 'c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c'
SORT = b'units.sort((a,b)=>a.x-b.x);'
DRAW = b'drawFallenUnits(dt);' + SORT + b'const af320Order=units.slice().sort('
TICK = b'  af222Meas=true;af222T0=performance.now();\n  // Use one bounded simulation delta'
EDITS = (
    (DRAW, DRAW.replace(SORT, b'')),
    (TICK, TICK.replace(b'  // Use one', b'  // Keep the legacy x ordering at simulation entry, independent of drawing.\n  ' + SORT + b'\n  // Use one')),
)


def replace(source, edits):
    for before, after in edits:
        if source.count(before) != 1:
            raise ValueError(f'expected a unique anchor: {before!r}')
        source = source.replace(before, after, 1)
    return source


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('candidate', type=Path)
    args = parser.parse_args()
    base = args.source.read_bytes()
    if hashlib.sha256(base).hexdigest() != BASE or base.count(SORT) != 1:
        raise ValueError('expected the exact Phase 28 ordering source')
    candidate = replace(base, EDITS)
    if replace(candidate, [(after, before) for before, after in reversed(EDITS)]) != base:
        raise ValueError('candidate cannot be reverted byte for byte')
    with args.candidate.open('xb') as output:
        output.write(candidate)
    print(hashlib.sha256(candidate).hexdigest())


if __name__ == '__main__':
    main()
