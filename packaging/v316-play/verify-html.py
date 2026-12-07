from pathlib import Path
import hashlib, sys
old, new = (Path(s).read_bytes() for s in sys.argv[1:])
assert hashlib.sha256(old).hexdigest() == 'bfaeab199720093951932e12c0770b1511f1f6cc5a1a436e05fede4dc679d1ed'
# Match the same two exact slots as the already verified V315 reconstruction.
for a,b in ((b'content="v3.60.315"',b'content="v3.60.316"'),(b'<title>Arena Forge Pro v3.60.315</title>',b'<title>Arena Forge Pro v3.60.316</title>')):
    count = old.count(a)
    assert count == 1, (a, count)
    old = old.replace(a,b,1)
assert old == new, "Version bump changed game bytes beyond the two release labels"
for marker in (b'window.afNativeBattleQA=',b'window.afEntryWatch=',b'window.qaReaction=',b'window.nineQA='):
    assert marker not in new, marker
