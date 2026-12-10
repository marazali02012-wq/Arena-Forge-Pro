#!/usr/bin/env python3
"""Apply the existing solo Colossus contact order to the mixed WebGL/Canvas renderer."""
import argparse
from hashlib import sha256
from pathlib import Path

BASE = 'c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c'
LIMIT = b"if(af321Mode==='2d'&&gameMode==='boss'&&!window.__AFPOnlineContext?.active&&window.__AFPColossusPvEContext?.active){"
DIRECT = b" const im=afpColossusAtlasImageV36074(kind);if(!im)return false;\n const cellW="
EDITS = (
    (LIMIT, LIMIT.replace(b"af321Mode==='2d'", b"(af321Mode==='2d'||af321Mode==='gl')")),
    (DIRECT, DIRECT.replace(b' const cellW=', b" // Composite earlier rig bodies before painting the direct Canvas giant.\n if(af321Mode==='gl'&&AF321.queueLength())af316FlushLaneDepth();\n const cellW=")),
)


def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('expected the exact Phase 28 baseline')
    candidate = source
    for before, after in EDITS:
        if candidate.count(before) != 1:
            raise ValueError(f'non-unique anchor {before!r}')
        candidate = candidate.replace(before, after, 1)
    restored = candidate
    for before, after in reversed(EDITS):
        restored = restored.replace(after, before, 1)
    if restored != source:
        raise ValueError('candidate cannot be reverted byte for byte')
    return candidate


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    candidate = build(args.source.read_bytes())
    with args.destination.open('xb') as out:
        out.write(candidate)
    print(sha256(candidate).hexdigest())
