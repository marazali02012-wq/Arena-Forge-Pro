"""RC1.5 Android stamp and referee derivation (3.60.327).

Input: exact M11 candidate 0fde819a… (FL3 → QA326 → C55 → FX → Swing → M10 → M59 → M11).
Client: only the two display markers v3.60.326 → v3.60.327 (build_aab.sh requires the stamp).
Referee: the same bytes with the markers set to 316, exactly as referee326.py/build_rc.py do before android_stamp;
the engine is byte-identical to the client, so client/referee parity holds.
Expected hashes are pinned here; nothing is derived from the input.
Usage: python3 rc15_stamp.py INPUT.html OUT_DIR   (OUT_DIR must not exist)
"""
from pathlib import Path
from hashlib import sha256
import sys

BASE = '0fde819a0fb7cdf1d234bcc638d8c16e3e327e4b556cfe2118305cc0b6a4f5db'
CLIENT = '94a8747f45e986498c8d38d91d1d527a26df0fb700a7c5883f64591a3afc21da'
REFEREE = '35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b'
MARKERS = (b'<meta name="afp-build" content="v3.60.326" />', b'<title>Arena Forge Pro v3.60.326</title>')


def stamp(raw, code):
    out = raw
    for m in MARKERS:
        assert out.count(m) == 1, m
        out = out.replace(m, m.replace(b'326', code))
    return out


def build(raw):
    assert sha256(raw).hexdigest() == BASE, 'wrong input'
    client, referee = stamp(raw, b'327'), stamp(raw, b'316')
    assert sha256(client).hexdigest() == CLIENT and sha256(referee).hexdigest() == REFEREE
    return client, referee


if __name__ == '__main__':
    client, referee = build(Path(sys.argv[1]).read_bytes())
    out = Path(sys.argv[2])
    out.mkdir(mode=0o700)
    for name, data in (('index.html', client), ('referee.html', referee)):
        with open(out / name, 'xb') as f:
            f.write(data)
    print(CLIENT, 'index.html')
    print(REFEREE, 'referee.html')
