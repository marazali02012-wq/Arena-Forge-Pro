#!/usr/bin/env python3
"""M01 rollback: preserve the exact accepted Alize baseline and original sword renderer."""
import argparse
import hashlib
from pathlib import Path

BASE = '002e531126df429802973a55219ca53ba7d12a1709b6edd9b8cd038f65668112'

def patch(raw):
    if hashlib.sha256(raw).hexdigest() != BASE:
        raise ValueError('expected accepted Alize v2 candidate')
    # Rejected gold strokes and unapproved caption offset are not applied.
    # Returning the exact input preserves every existing renderer and mechanic.
    return raw

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    if a.source.resolve() == a.output.resolve():
        p.error('separate output required')
    a.output.write_bytes(patch(a.source.read_bytes()))
