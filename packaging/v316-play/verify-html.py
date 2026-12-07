from pathlib import Path
import sys
old, new = (Path(s).read_bytes() for s in sys.argv[1:])
for a,b in ((b'<meta name="afp-build" content="v3.60.315">',b'<meta name="afp-build" content="v3.60.316">'),(b'<title>Arena Forge Pro v3.60.315</title>',b'<title>Arena Forge Pro v3.60.316</title>')):
    assert old.count(a) == 1
    old = old.replace(a,b,1)
assert old == new
for marker in (b'window.afNativeBattleQA=',b'window.afEntryWatch=',b'window.qaReaction=', b'window.nineQA='):
    assert marker not in new
