#!/usr/bin/env python3
"""Compose the shared Phase 27 playable. Phase 26 and older rollbacks use build_current.py."""
import argparse
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

SHARED_SHA = '30124655affe6ff9f81e7338875607e980b59d7849b8352999ae0c5dbb6bd9f3'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('v320', type=Path)
    parser.add_argument('a01_delta', type=Path)
    parser.add_argument('a02_source', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    with TemporaryDirectory(prefix='arena-shared-') as temp:
        phase26, g04, final = (Path(temp) / name for name in ('phase26.html', 'g04.html', 'shared.html'))
        for command in (
            [root / 'build_current.py', args.v320, phase26, args.a01_delta],
            [root.parent / 'q06-hit-truth/apply.py', phase26, g04],
            [root.parent / 'a02-chatgpt-art/build.py', g04, args.a02_source, final],
        ):
            subprocess.run([sys.executable, *command], check=True)
        with final.open('rb') as source:
            if hashlib.file_digest(source, 'sha256').hexdigest() != SHARED_SHA:
                raise SystemExit('Shared candidate SHA-256 mismatch')
            source.seek(0)
            with args.output.open('xb') as sink:
                shutil.copyfileobj(source, sink)


if __name__ == '__main__':
    main()
