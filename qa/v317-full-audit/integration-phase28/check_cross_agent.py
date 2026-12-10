#!/usr/bin/env python3
"""Run existing online source guard against exact Phase28 and isolated M01 V2."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

BASE = 'd47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
V2 = 'efd46f6bfe8f363057e465a830e6a69a7f77f7a2515385c8dc7b84c7d0061d37'
GUARD = 'f6134a8c1afdbf44503fc113d3d1d9e1f265b49f'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def verify(base, candidate, guard):
    old, new, script = base.read_bytes(), candidate.read_bytes(), guard.read_bytes()
    require(sha(old) == BASE and sha(new) == V2, 'unexpected input hash')
    git_blob = hashlib.sha1(b'blob %d\0' % len(script) + script).hexdigest()
    require(git_blob == GUARD and script.count(BASE.encode()) == 1, 'unexpected guard')
    with TemporaryDirectory() as work:
        work = Path(work)
        runner = work / 'guard.cjs'

        def run(data, path):
            runner.write_bytes(script.replace(BASE.encode(), sha(data).encode(), 1))
            return subprocess.run(['node', str(runner), str(path)], capture_output=True, text=True, timeout=30)

        baseline = run(old, base)
        patched = run(new, candidate)
        require(baseline.returncode == patched.returncode == 0, 'online guard failed')
        a, b = json.loads(baseline.stdout), json.loads(patched.stdout)
        require(a['passed'] == b['passed'] == 4 and a['cases'] == b['cases'], 'case mismatch')
        require(a['sha256'] == BASE and b['sha256'] == V2, 'result hash mismatch')
        mutations = [
            ('follower_calls_authority', b'try{af36FillAllyHand();}catch(_){}', b'try{af36FillHands();}catch(_){}'),
            ('late_draw_at_exact_deadline', b'af264AllyDraws[0]<=elapsed', b'af264AllyDraws[0]<elapsed'),
        ]
        rejected = []
        mutant = work / 'mutant.html'
        for label, before, after in mutations:
            require(new.count(before) == 1, 'nonunique mutation anchor: ' + label)
            broken = new.replace(before, after, 1)
            mutant.write_bytes(broken)
            result = run(broken, mutant)
            # The temporary guard uses the mutant hash: rejection must be from its assertions.
            require(result.returncode != 0 and 'AssertionError' in result.stderr, 'mutation escaped: ' + label)
            rejected.append(label)
        return {'base_sha256': BASE, 'candidate_sha256': V2, 'guard_git_blob': GUARD,
                'base_cases': a['passed'], 'candidate_cases': b['passed'], 'mutations_rejected': rejected,
                'scope': 'controlled source regression; no live PvP, full match or visual approval',
                'release_approved': False}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('base', 'candidate', 'guard'):
        p.add_argument(name, type=Path)
    a = p.parse_args()
    print(json.dumps(verify(a.base, a.candidate, a.guard), indent=2))
