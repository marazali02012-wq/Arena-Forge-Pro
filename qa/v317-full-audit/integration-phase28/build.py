#!/usr/bin/env python3
"""Assemble an isolated playable candidate from the exact private Phase 28 HTML."""
import argparse
import importlib.util
from hashlib import sha256
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import g02_draw_order
import g03_colossus_layers
import g09_numbers
from verify_combined_candidates import BASE, PATCHES

FINAL_SHA = 'd47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'


def load_stride_module(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'm01-stride' / f'{name}.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def change(source, edits):
    for original, candidate in edits:
        if source.count(original) != 1 or source.count(candidate) != 0:
            raise ValueError(f'conflicting or missing anchor: {original[:100]!r}')
        source = source.replace(original, candidate, 1)
    return source


def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('expected exact Phase 28 source')
    stride = load_stride_module('apply')
    contact = load_stride_module('contact')
    m01 = stride.build(source)
    candidate = contact.build(m01)
    edits = [
        (old.encode(), new.encode())
        for group in PATCHES.values() for old, new in group
    ] + list(g02_draw_order.EDITS) + list(g03_colossus_layers.EDITS) + list(g09_numbers.EDITS)
    final = change(candidate, edits)
    in_reverse_order = change(candidate, reversed(edits))
    if final != in_reverse_order:
        raise ValueError('integration edits are order-dependent')
    recovered = change(final, [(new, old) for old, new in reversed(edits)])
    if recovered != candidate:
        raise ValueError('integration rollback failed')
    if sha256(final).hexdigest() != FINAL_SHA:
        raise ValueError('integration HTML differs from the tested candidate')
    return final


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    result = build(args.source.read_bytes())
    with args.destination.open('xb') as output:
        output.write(result)
    print(sha256(result).hexdigest())
