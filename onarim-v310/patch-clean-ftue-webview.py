#!/usr/bin/env python3
"""Scoped first-player tutorial viewport fallback; no tutorial bypass or gameplay changes."""
import argparse
import hashlib
from pathlib import Path

BASE = 'c2096bd2486dc1c5828545d31450e6d898aaf28333857a8d2c131c8ded422a15'
ANCHORS = (
    '#afpFtue{position:fixed;inset:0;',
    '#afpFtue .f-slide{position:absolute;inset:0;',
    '#afpFtue .f-shade{position:absolute;inset:0;',
    '#afpFtue .f-gift{position:absolute;inset:0;',
)
FALLBACK = 'top:0;right:0;bottom:0;left:0;inset:0;'


def patch(raw):
    if hashlib.sha256(raw).hexdigest() != BASE:
        raise ValueError('not exact verified home compatibility candidate')
    text = raw.decode('utf-8')
    for anchor in ANCHORS:
        if text.count(anchor) != 1:
            raise ValueError('unexpected tutorial selector: '+anchor)
        text = text.replace(anchor, anchor.replace('inset:0;', FALLBACK), 1)
    return text.encode('utf-8')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    if a.source.resolve() == a.output.resolve():
        p.error('use a separate output')
    a.output.write_bytes(patch(a.source.read_bytes()))
