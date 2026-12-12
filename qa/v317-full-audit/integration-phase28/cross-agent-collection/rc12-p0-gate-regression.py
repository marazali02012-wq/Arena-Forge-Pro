#!/usr/bin/env python3
"""Offline shell gate regression; stubbed tests, not a game/server test."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

BASE = '5d869bb9fc489b71e7e19caf04d149f8ab249fa5'
FIXED = '073d31b06184ecae838b11f633881210e324eb53'

def blob(data):
    return hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()

def write(root, name, data, executable=False):
    p = root / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(data)
    if executable:
        p.chmod(0o755)

source = Path(sys.argv[1]).read_bytes()
patch = Path(sys.argv[2]).resolve()
assert blob(source) == BASE, 'Wrong RC1.2 script blob; re-review before applying.'
with tempfile.TemporaryDirectory(prefix='afp-gate-') as tmp:
    root = Path(tmp)
    target = root / 'yayin/rc1/p0-tests.sh'
    target.parent.mkdir(parents=True)
    target.write_bytes(source)
    (target.parent / 'original.sh').write_bytes(source)
    subprocess.run(['git', 'apply', '--check', str(patch)], cwd=root, check=True)
    subprocess.run(['git', 'apply', str(patch)], cwd=root, check=True)
    assert blob(target.read_bytes()) == FIXED
    subprocess.run(['bash', '-n', str(target)], check=True)
    for name in ['referee.html', 'index.html', 'stage-c5v2.html']:
        write(root, 'out/' + name, '')
    write(root, 'sunucu/kolosus/host.cjs', "const PIN='" + '0'*64 + "'\n")
    write(root, 'sunucu/qa/mode-ledger.test.cjs', "digest('hex'),'" + '0'*64 + "'\n")
    write(root, 'yayin/rc1/fresh-pg.sh', '''#!/bin/bash
if [[ "$*" == *server-db-chain.cjs* && "$FAIL_AT" == first ]]; then
    printf 'not ok 1\\n# fail 1\\n'; exit 1
fi
printf 'ok 1\\n# pass 1\\n# fail 0\\n'
''', True)
    write(root, 'mockbin/node', '''#!/bin/bash
if [[ "$*" == *native_rc.cjs* && "$FAIL_AT" == native ]]; then
    printf 'not ok 1\\n# fail 1\\n'; exit 1
fi
printf 'ok 1\\n# tests 1\\n# pass 1\\n# fail 0\\n'
''', True)
    report = []
    for script in ['original.sh', 'p0-tests.sh']:
        for mode in ['none', 'first', 'native']:
            env = dict(os.environ, PATH=str(root/'mockbin') + ':' + os.environ['PATH'], FAIL_AT=mode)
            p = subprocess.run(['bash', str(target.parent/script), str(root/'out'), str(root/'sunucu')], env=env, capture_output=True, text=True)
            expected = 0 if script == 'original.sh' or mode == 'none' else 1
            report.append(dict(script=script, scenario=mode, exit=p.returncode, expected=expected))
            assert p.returncode == expected, (report[-1], p.stderr)
    (root/'out/stage-c5v2.html').unlink()
    p = subprocess.run(['bash', str(target), str(root/'out'), str(root/'sunucu')], env=dict(os.environ, PATH=str(root/'mockbin') + ':' + os.environ['PATH'], FAIL_AT='none'), capture_output=True)
    assert p.returncode != 0
    report.append(dict(script='p0-tests.sh', scenario='missing_c5', exit=p.returncode, expected='nonzero'))
    subprocess.run(['git', 'apply', '-R', '--check', str(patch)], cwd=root, check=True)
    subprocess.run(['git', 'apply', '-R', str(patch)], cwd=root, check=True)
    assert target.read_bytes() == source
    print(json.dumps(report, indent=2))
