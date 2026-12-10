#!/usr/bin/env python3
"""Install the exact verified Phase 28 HTML from its three private ZIP parts."""
import argparse
import hashlib
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from parts import join

FINAL = 'd47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
PARTS = (
    '9ab2cf029b0dbcfa41cccc36fb0afbda1c83e653999579be26406c3c233d90f3',
    'a219755144a644d7e9ae64ce364073dc1c240c5a3b9efb5226c3596c45396162',
    '7603a42265513f084e2d0c9e103ef209e7bc9674d6421456d5c9449613e37552',
)


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def install(delivery, output):
    paths = [delivery / f'Arena-Faz28-Integration-part-{i:02d}.zip' for i in range(1, 4)]
    if set(delivery.glob('Arena-Faz28-Integration-part-*.zip')) != set(paths):
        raise ValueError('expected exactly the three verified ZIP parts')
    if output.exists() or output.is_symlink():
        raise FileExistsError(output)
    with TemporaryDirectory(dir=output.parent) as tmp:
        # Verify private copies so source changes cannot bypass the hash gate.
        copies = []
        for path, expected in zip(paths, PARTS):
            copy = Path(tmp) / path.name
            with path.open('rb') as src, copy.open('xb') as dst:
                data = src.read(30_000_001)
                if len(data) > 30_000_000 or hashlib.sha256(data).hexdigest() != expected:
                    raise ValueError(f'unverified ZIP part: {path.name}')
                dst.write(data)
            copies.append(copy)
        candidate = Path(tmp) / 'index.html'
        join(copies, candidate)
        if sha(candidate) != FINAL:
            raise ValueError('restored HTML is not the verified candidate')
        # Atomic, no-overwrite publication on the same filesystem.
        os.link(candidate, output)
    return FINAL


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('delivery', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    print('INSTALL_OK', install(args.delivery, args.output))
