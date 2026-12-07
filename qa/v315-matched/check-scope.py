import re
import sys
from pathlib import Path

html = Path(sys.argv[1]).read_bytes()
motor = re.findall(rb'^<script data-bundled="afp_motor\.js">\s*\n(.*?)^</script>', html, re.MULTILINE | re.DOTALL)
assert len(motor) == 1
anchors = [
    b'function af349ArenaKeyForCurrentMode(){',
    b'const AFP295_STATE=',
    b'window.afNativeBattleQA=',
    b'   startMatched(forceCanvas,classic){',
    b'   mapState:()=>(',
]
assert all(motor[0].count(anchor) == 1 for anchor in anchors)
Path(sys.argv[2]).write_bytes(motor[0])
