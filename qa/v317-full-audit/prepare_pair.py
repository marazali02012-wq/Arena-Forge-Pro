#!/usr/bin/env python3
"""Offline, exact input and candidate preparation. No network, no publishing."""
import argparse, hashlib, zipfile
from pathlib import Path
from verify_combined_candidates import BASE, PATCHES, patch, digest
CAND='d413d237e402b7567c3390716b25d78325555582e3688f238a2665d23ffa4447'
ZIP_SHA='4dde5468dce47446245fe24bb6eb1b31540efd07fe68b335d7957400b4fcd825'
p=argparse.ArgumentParser(description=__doc__);p.add_argument('archive',type=Path);p.add_argument('directory',type=Path);a=p.parse_args()
with a.archive.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==ZIP_SHA,'wrong input ZIP'
with zipfile.ZipFile(a.archive) as z:
 assert z.namelist()==['index.html'] and z.testzip() is None
 raw=z.read('index.html')
assert digest(raw)==BASE
merged=patch(raw,PATCHES);assert digest(merged)==CAND and patch(merged,reversed(PATCHES),reverse=True)==raw
a.directory.mkdir(parents=True,exist_ok=False)
for name,data in [('base.html',raw),('combined.html',merged)]:
 with (a.directory/name).open('xb') as f:f.write(data)
 print(name,digest(data),len(data))
