#!/usr/bin/env python3
"""Build an isolated M01 stride candidate from the exact Phase 28 input."""
import argparse
import hashlib
from pathlib import Path

BASE_SHA = 'c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c'
OLD = b"bt==='beast'?.16:.125)*Hs;"
NEW = b"bt==='beast'?.16:K.name==='af37_kilicli_asker'?.155:.125)*Hs;"


def build(raw):
    if hashlib.sha256(raw).hexdigest() != BASE_SHA or raw.count(OLD) != 1:
        raise ValueError('expected the exact Phase 28 stride source')
    candidate = raw.replace(OLD, NEW, 1)
    if candidate.count(NEW) != 1 or candidate.replace(NEW, OLD, 1) != raw:
        raise ValueError('candidate cannot be reverted byte for byte')
    return candidate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('candidate', type=Path)
    args = parser.parse_args()
    candidate = build(args.source.read_bytes())
    with args.candidate.open('xb') as output:
        output.write(candidate)
    print(hashlib.sha256(candidate).hexdigest())


if __name__ == '__main__':
    main()
