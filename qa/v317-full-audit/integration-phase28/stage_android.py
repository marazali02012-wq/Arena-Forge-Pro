#!/usr/bin/env python3
"""Prepare exact Phase 28 assets in a new private Android source-set directory.
Not an APK/AAB builder. Never modify the tracked Android project.
Usage: python stage_android.py VERIFIED.html NEW_ASSET_ROOT [--current]
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

EXPECTED = 'd47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
CURRENT = '80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d'


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def stage(source, root, expected=EXPECTED):
    source, root = Path(source), Path(root)
    if not source.is_file():
        raise ValueError('missing HTML')
    if os.path.lexists(root):
        raise FileExistsError(root)
    # Copy and hash the same byte stream; do not trust a pre-copy digest.
    with TemporaryDirectory(dir=root.parent) as tmp:
        candidate = Path(tmp) / 'index.html'
        digest = hashlib.sha256()
        with source.open('rb') as src, candidate.open('xb') as dst:
            while chunk := src.read(1024 * 1024):
                digest.update(chunk)
                dst.write(chunk)
        if digest.hexdigest() != expected or sha(candidate) != expected:
            raise ValueError('wrong Phase 28 HTML')
        root.mkdir(exist_ok=False)
        target = root / 'www' / 'index.html'
        try:
            target.parent.mkdir()
            os.link(candidate, target)
        except BaseException:
            if target.exists():
                target.unlink()
            if target.parent.exists():
                target.parent.rmdir()
            root.rmdir()
            raise
    return {'sha256': expected, 'bytes': target.stat().st_size,
            'relative_asset': 'www/index.html', 'apk_aab_built': False}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('new_asset_root', type=Path)
    p.add_argument('--current', action='store_true', help='stage the QA build pinned at 80397c5')
    a = p.parse_args()
    print(json.dumps(stage(a.source, a.new_asset_root, CURRENT if a.current else EXPECTED), indent=2))
