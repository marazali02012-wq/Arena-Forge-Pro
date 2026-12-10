#!/usr/bin/env python3
"""Split a private playable HTML into independently readable ZIP parts and restore it."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile

PART_SIZE = 22_000_000


def digest(data):
    return sha256(data).hexdigest()


def split(source, output):
    html = source.read_bytes()
    compressed = BytesIO()
    with ZipFile(compressed, 'w', ZIP_DEFLATED, compresslevel=5) as package:
        package.writestr('index.html', html)
    blob = compressed.getvalue()
    parts = [blob[i:i+PART_SIZE] for i in range(0, len(blob), PART_SIZE)]
    manifest = {'html_sha256': digest(html), 'zip_sha256': digest(blob),
                'chunks': [digest(p) for p in parts]}
    output.mkdir(parents=True, exist_ok=False)
    for i, part in enumerate(parts):
        path = output / f'Arena-Faz28-Integration-part-{i+1:02d}.zip'
        with ZipFile(path, 'x', ZIP_STORED) as package:
            package.writestr('manifest.json', json.dumps({**manifest, 'index': i}, sort_keys=True))
            package.writestr('payload.bin', part)
        if path.stat().st_size > 30_000_000:
            raise ValueError('ZIP part exceeds 30 MB')
    print(json.dumps(manifest))


def join(paths, output):
    manifest = None
    chunks = {}
    for path in paths:
        with ZipFile(path) as package:
            part = json.loads(package.read('manifest.json'))
            index = part.pop('index')
            if manifest is None:
                manifest = part
            if part != manifest or index in chunks or not 0 <= index < len(part['chunks']):
                raise ValueError('mixed, duplicate or invalid ZIP part')
            payload = package.read('payload.bin')
            if digest(payload) != part['chunks'][index]:
                raise ValueError('wrong part hash')
            chunks[index] = payload
    if len(chunks) != len(manifest['chunks']):
        raise ValueError('missing ZIP part')
    blob = b''.join(chunks[i] for i in range(len(chunks)))
    if digest(blob) != manifest['zip_sha256']:
        raise ValueError('wrong complete ZIP hash')
    with ZipFile(BytesIO(blob)) as package:
        html = package.read('index.html')
    if digest(html) != manifest['html_sha256']:
        raise ValueError('wrong restored HTML hash')
    with output.open('xb') as file:
        file.write(html)
    print(manifest['html_sha256'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest='command', required=True)
    build = subs.add_parser('split')
    build.add_argument('source', type=Path)
    build.add_argument('output', type=Path)
    restore = subs.add_parser('join')
    restore.add_argument('output', type=Path)
    restore.add_argument('parts', type=Path, nargs='+')
    args = parser.parse_args()
    if args.command == 'split':
        split(args.source, args.output)
    else:
        join(args.parts, args.output)
