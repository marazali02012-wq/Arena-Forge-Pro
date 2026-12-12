#!/usr/bin/env python3
"""Phase 28 AFQV same-stage retry presentation fix; no settlement edit."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path

BASE = 'd47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
CANDIDATE = 'c46a15b7dc1571164b363bd5fbb7a45de2f96ced59ca45d32f0965dac6d1d92b'
a=b"function bindHud(){const hud=$('hud');if(!hud||hud.__afqvObs)return !!hud;live=hud.classList.contains('battle-live');\n hud.__afqvObs=new MutationObserver(()=>{const l=hud.classList.contains('battle-live');if(l&&!live){takeStart();wasPlaying=true;}live=l;});"
b=b"function bindHud(){const hud=$('hud');if(!hud||hud.__afqvObs)return !!hud;const active=()=>hud.classList.contains('battle-live')&&!hud.classList.contains('battle-ended');live=active();\n hud.__afqvObs=new MutationObserver(()=>{const l=active();if(l&&!live){takeStart();wasPlaying=true;}live=l;});"


def build(source, reverse=False):
    prior, after = (CANDIDATE, BASE) if reverse else (BASE, CANDIDATE)
    old, new = (b, a) if reverse else (a, b)
    if sha256(source).hexdigest() != prior:
        raise ValueError('Wrong exact Phase 28 HTML SHA-256')
    if source.count(old) != 1 or source.count(new):
        raise ValueError('AFQV anchor missing or not unique')
    result = source.replace(old, new, 1)
    if result.count(new) != 1 or result.replace(new, old, 1) != source:
        raise ValueError('AFQV replacement does not reverse byte-for-byte')
    if sha256(result).hexdigest() != after:
        raise ValueError('Unexpected output SHA-256')
    return result


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('destination', type=Path)
    parser.add_argument('--reverse', action='store_true')
    args = parser.parse_args()
    result = build(args.source.read_bytes(), args.reverse)
    with args.destination.open('xb') as output:
        output.write(result)
    print(sha256(result).hexdigest())
