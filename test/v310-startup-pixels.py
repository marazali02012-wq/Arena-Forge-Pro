#!/usr/bin/env python3
"""Fail on missing, corrupt, blank or incorrect-size native startup screenshots.
Nonblank is only a prerequisite, not a human visual or gameplay acceptance.
"""
import argparse
from collections import Counter
from pathlib import Path
from PIL import Image


def inspect(path, expected):
    with Image.open(path) as im:
        if im.format != 'PNG' or im.size != expected:
            raise ValueError(f'{path}: expected PNG {expected}, got {im.format} {im.size}')
        im.load()
        pixels = Counter(im.convert('RGB').getdata())
    dominant = max(pixels.values()) / (expected[0] * expected[1])
    if len(pixels) < 8 or dominant >= .995:
        raise ValueError(f'{path}: blank/single-color screen ({len(pixels)} colors, {dominant:.3%} dominant)')
    return {'size': expected, 'colors': len(pixels), 'dominant': round(dominant, 6)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    args = parser.parse_args()
    for name, size in [('arena-360x740.png', (740, 360)), ('arena-375x667.png', (667, 375))]:
        print(name, inspect(args.folder / name, size))


if __name__ == '__main__':
    main()
