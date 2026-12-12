"""Reuse Dot's pinned scenarios without publishing the private HTML."""
from pathlib import Path
import hashlib, subprocess, os, sys, tempfile
mode, source, output = sys.argv[1:]
assert mode in ('sky', 'tower', 'secret')
base = '79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
pin = '345b71040e8859850ba5beacf18626a6066fb2fdb05974b0d9683eb3571b9393'
assert hashlib.sha256(Path(source).read_bytes()).hexdigest() == pin
ref = '13e8ad627af6132ec3199097518ede26ce603ffd:qa/v317-full-audit/phase28-p0-nine-mode-qa/smoke/'
with tempfile.TemporaryDirectory() as tmp:
    for name in ['checkpoint', mode]:
        code = subprocess.check_output(['git', 'show', ref+name+'.py']).decode()
        if name == mode:
            assert code.count(base) == 1
        Path(tmp, name+'.py').write_text(code.replace(base, pin))
    os.environ.setdefault('CHROME', '/usr/bin/chromium')
    args = [] if mode == 'sky' else [mode]
    subprocess.run([sys.executable, str(Path(tmp,mode+'.py')), source, output, *args,'800'],check=True)
