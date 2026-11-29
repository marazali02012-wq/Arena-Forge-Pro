#!/usr/bin/env python3
"""Transactional application of the five tested M01 patches on prepared v310 HTML.
Does not restore a version, modify other cards, build Android or deploy anything.
"""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PATCHES = (
    ("sword", b"/* AF310_M01_ANIMATION */"),
    ("locomotion", b"// AF310_M01_LOCOMOTION:"),
    ("formation", b"function af310M01FormationDY("),
    ("snapshot", b"/* AF310_M01_SNAPSHOT */"),
    ("label", b"/* AF310_M01_CLEAR_LABEL */"),
)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", nargs="?", type=Path, default=HERE.parent/"app/src/main/assets/www/index.html")
    args = parser.parse_args()
    target = args.html.resolve(strict=True)
    original = target.read_bytes()
    counts = [original.count(marker) for _, marker in PATCHES]
    if counts == [1]*len(PATCHES):
        print("M01 already applied:", sha(original))
        return
    if any(counts):
        raise SystemExit("M01 partial or duplicate state; restore verified source before applying.")
    # Stage every write on the same filesystem, never mutate the actual HTML on a failed anchor.
    with tempfile.TemporaryDirectory(prefix=".m01-stage-", dir=target.parent) as td:
        staged = Path(td)/"index.html"
        shutil.copy2(target, staged)
        for name, marker in PATCHES:
            subprocess.run([sys.executable, str(HERE/f"patch-m01-{name}.py"), str(staged)], check=True)
            if staged.read_bytes().count(marker) != 1:
                raise SystemExit("Missing/duplicate M01 patch marker: "+name)
        final = staged.read_bytes()
        if [final.count(marker) for _, marker in PATCHES] != [1]*len(PATCHES):
            raise SystemExit("M01 marker verification failed")
        if target.read_bytes() != original:
            raise SystemExit("HTML changed concurrently; refused to overwrite.")
        os.replace(staged, target)
    print("M01 base SHA256:", sha(original))
    print("M01 final SHA256:", sha(final))

if __name__ == "__main__":
    main()
