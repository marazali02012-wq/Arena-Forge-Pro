"""Skip enemy acquisition when the current target has already passed retention checks."""
import argparse
import hashlib
from pathlib import Path

BASE = 'c2501acd0986effa1361b92f18cb297bb179039022084a6024661a5fef26391d'
EDITS = (
    (b'    for(const e of units){\n      if(af303PortalHold)break; /* v3.60.303: kilitli birim yeni hedef aramaz */',
     b'    if(!af303PortalHold&&!retainRangeTarget)for(const e of units){'),
    (b'if(!sameLane||retainRangeTarget||!forward)continue;', b'if(!sameLane||!forward)continue;'),
)


def build(source, output):
    original = source.read_bytes()
    if hashlib.sha256(original).hexdigest() != BASE:
        raise ValueError('Expected the exact 21-patch candidate')
    data = original
    for old, new in EDITS:
        if data.count(old) != 1 or new in data:
            raise ValueError('Target loop signature mismatch')
        data = data.replace(old, new)
    with output.open('xb') as stream:
        stream.write(data)
    print(hashlib.sha256(data).hexdigest())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    build(args.source, args.output)
