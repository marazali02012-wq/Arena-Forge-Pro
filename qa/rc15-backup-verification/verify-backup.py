#!/usr/bin/env python3
"""QA candidate: authenticated decryption and exact manifest verification before extraction."""
import argparse
import hashlib
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import tarfile
import tempfile


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def canonical(name):
    # The current backup files have plain ASCII names. Refuse unusual paths.
    if name in ('.', './'):
        return ''
    if name.startswith('./'):
        name = name[2:]
    name = name.rstrip('/')
    parts = name.split('/')
    require(bool(name) and all(re.fullmatch(r'[A-Za-z0-9_.-]+', p) and p not in ('.', '..') for p in parts), 'unsafe archive path')
    return str(PurePosixPath(name))


def unpack_verified(archive, stage):
    with tarfile.open(archive, 'r:') as tar:
        members = {}
        dirs = set()
        for m in tar:
            name = canonical(m.name)
            require(m.isfile() or m.isdir(), 'links and special files forbidden')
            if m.isdir():
                require(name not in dirs and name not in members, 'duplicate archive entry')
                dirs.add(name)
                continue
            require(name and name not in members and name not in dirs, 'duplicate archive entry')
            members[name] = m
        require('MANIFEST.sha256' in members, 'manifest missing')
        manifest = tar.extractfile(members['MANIFEST.sha256']).read().decode('ascii')
        expected = {}
        for line in manifest.splitlines():
            match = re.fullmatch(r'([a-f0-9]{64}) [ *](.+)', line)
            require(match is not None, 'invalid manifest line')
            name = canonical(match[2])
            require(name and name != 'MANIFEST.sha256' and name not in expected, 'duplicate or invalid manifest entry')
            expected[name] = match[1]
        require(bool(expected) and set(members) == set(expected) | {'MANIFEST.sha256'}, 'archive/manifest membership mismatch')
        for name in members:
            dest = stage / name
            dest.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
            with tar.extractfile(members[name]) as src, dest.open('xb') as out:
                shutil.copyfileobj(src, out)
            dest.chmod(0o600)
            if name in expected:
                require(digest(dest) == expected[name], 'plaintext hash mismatch: ' + name)
    return len(expected)


def verify(archive, dest, expected_ciphertext, identity=None):
    archive = Path(archive).resolve(strict=True)
    dest = Path(dest).absolute()
    require(re.fullmatch(r'[a-f0-9]{64}', expected_ciphertext or '') is not None, 'approved full ciphertext SHA-256 required')
    require(not os.path.lexists(dest), 'output exists')
    require(digest(archive) == expected_ciphertext, 'ciphertext hash mismatch')
    old_umask = os.umask(0o077)
    try:
        with tempfile.TemporaryDirectory(prefix='.afp-verify-', dir=dest.parent) as work:
            work = Path(work)
            plaintext = work / 'decrypted.tar'
            command = ['age', '-d', '-i', str(identity), str(archive)] if identity else ['gpg', '--batch', '-q', '-d', str(archive)]
            with plaintext.open('xb') as out:
                subprocess.run(command, stdout=out, check=True)
            require(digest(archive) == expected_ciphertext, 'ciphertext changed during verification')
            stage = work / 'verified'
            stage.mkdir(mode=0o700)
            count = unpack_verified(plaintext, stage)
            # Exclusive creation; no overwrite. Publish only authenticated and verified files.
            dest.mkdir(mode=0o700)
            try:
                for item in stage.iterdir():
                    item.rename(dest / item.name)
            except BaseException:
                shutil.rmtree(dest)
                raise
    finally:
        os.umask(old_umask)
    return count


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archive', type=Path)
    p.add_argument('destination', type=Path)
    p.add_argument('--ciphertext-sha256', required=True)
    p.add_argument('--age-identity', type=Path)
    a = p.parse_args()
    print('verified', verify(a.archive, a.destination, a.ciphertext_sha256, a.age_identity), 'files')


if __name__ == '__main__':
    main()
