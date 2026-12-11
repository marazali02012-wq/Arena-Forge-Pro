#!/usr/bin/env python3
"""Build the exact private Phase 28 QA HTML with the reviewed reward, reconnect and A04 animation changes."""
import argparse
import hashlib
import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from a04.apply import apply as apply_a04

PHASE = Path(__file__).resolve().parent
A04_SHA256 = "d4251dfbb2488ad49eb23b9c1b732b0e199542634de0db76101edb3459063cca"
CANDIDATE_SHA256 = 'a895baa2b0719caa742e584036c6670c51b11e06388f2e4f28f901652abb0e12'


def build(source, output):
    if output.exists() or output.is_symlink():
        raise FileExistsError(output)
    recipes = (
        PHASE.parents[1] / 'phase28-reward-ui-fast' / 'apply.py',
        PHASE / 'client-resume' / 'patch.py',
        PHASE / 'client-resume' / 'ack-guard.py',
    )
    with TemporaryDirectory(dir=output.parent) as tmp:
        for index, recipe in enumerate(recipes, 1):
            candidate = Path(tmp) / f'step-{index}.html'
            subprocess.run([sys.executable, str(recipe), str(source), str(candidate)], check=True)
            source = candidate
        with candidate.open('rb') as stream:
            digest = hashlib.file_digest(stream, 'sha256').hexdigest()
        if digest != CANDIDATE_SHA256:
            raise ValueError('unverified_combined_candidate')
        integrated = Path(tmp) / "a04.html"
        integrated.write_bytes(apply_a04(candidate.read_bytes().decode()).encode())
        with integrated.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if digest != A04_SHA256:
            raise ValueError("unverified_a04_candidate")
        os.link(integrated, output)
    return digest


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    print(build(args.source, args.output))
