#!/usr/bin/env python3
"""Reject missing, corrupt or near-uniform screenshots; not a visual acceptance substitute."""
import argparse
from collections import Counter
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile
from PIL import Image

REQUIRED = {
    'guest-dom-removed.png': (800, 360),
    'live-800.png': (800, 360),
    'live-800-stable.png': (800, 360),
    'live-740.png': (740, 360),
}


def probe(raw, size, battle=False):
    with Image.open(BytesIO(raw)) as im:
        if im.format != 'PNG' or im.size != size:
            raise ValueError(f'expected PNG {size}; got {im.format} {im.size}')
        im.verify()
    with Image.open(BytesIO(raw)) as im:
        rgb = im.convert('RGB')
        w, h = rgb.size
        # Inspect the field independently; a visible HUD cannot hide a blank field.
        area = rgb.crop((w//10, h//4, w*9//10, h*3//5)) if battle else rgb
        counts = Counter(area.getdata())
        dominant = max(counts.values()) / (area.width * area.height)
        return {'size': list(size), 'unique_colors': len(counts),
                'dominant_fraction': round(dominant, 6),
                'nonblank': dominant < .995 and len(counts) >= 8}


def gate(archive):
    results = {}
    with ZipFile(archive) as z:
        corrupt = z.testzip()
        if corrupt:
            raise ValueError('bad ZIP CRC: '+corrupt)
        for name, size in REQUIRED.items():
            if z.namelist().count(name) != 1:
                results[name] = {'nonblank': False, 'error': 'missing or duplicate image'}
                continue
            try:
                results[name] = probe(z.read(name), size, name.startswith('live-'))
            except (OSError, ValueError) as e:
                results[name] = {'nonblank': False, 'error': str(e)}
    return results


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archive', type=Path)
    a = p.parse_args()
    results = gate(a.archive)
    print(json.dumps(results, indent=2))
    raise SystemExit(0 if all(v['nonblank'] for v in results.values()) else 1)
