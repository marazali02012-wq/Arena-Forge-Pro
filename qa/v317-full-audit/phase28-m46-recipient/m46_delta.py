#!/usr/bin/env python3
"""Reversible insertion-only M46 draft, layered after M43; no original game bytes or assets bundled."""
import argparse
import hashlib
import os
from pathlib import Path
import tempfile

BASE = ('9ae3938651170def15fc214fa08dd09d7f7a988e780e1ec13195cb3698a71de9', 116058213)
CANDIDATE = ("6f59625486e72d0c1992d3d7723ed7594c11e8ed1ef9a338867eba02a7724afc", 116058638)

SITES = (('store_owner',
  56,
  '8c597b829dff28e0fb95f55638e804d82ab3e6c3340f9fd8a6fc79e567093caa',
  94,
  '99ad8098dc080a04c48eb107c5e3bfbfa67d783293d40e6202fd61269940e845',
  ((0, 0, 'const afM46FlaskOwners=new WeakMap();\n'),)),
 ('scope_recipient',
  54,
  'b90230e0e349551d3e7048285ed94152f3e86052770fff7dfa672e5625b89b52',
  385,
  '37d17b354bf6118fc57ac9ff6c2be4557d6c80f971c45c6bf7a8995a4020582b',
  ((0,
    0,
    "  const flaskImpact=f.card==='af37_zehirci'&&name==='fx_poison_flask'&&from===3&&to===11;\n"
    '  const victim=flaskImpact?afM46FlaskOwners.get(f):null;\n'
    '  const '
    'followFlask=victim&&victim.team!==f.team&&victim.lane===f.lane&&victim.hp>0&&Math.abs(victim.x-f.x0)<.012&&units.includes(victim);\n'),
   (12, 298, 'flaskImpact?(followFlask?af285Pos(victim):c):'))),
 ('record_recipient',
  62,
  'fd37f473b42659e7162ad976d58cb7a9fbc610f30eed47a578f67571fdc0964e',
  118,
  '1842db0a5e82c217b663f077bd64d7216e0323616db734d187d16216176edd60',
  ((4, 4, 'const flask='), (62, 74, '\n    if(flask)afM46FlaskOwners.set(flask,t);'))))

def sha(buf):
    return hashlib.sha256(buf).hexdigest()


def insertion_edits(segment, edits, reverse):
    result = []
    old_offset = 0
    for old_pos, new_pos, text in edits:
        p = new_pos if reverse else old_pos
        q = p + (len(text.encode()) if reverse else 0)
        if p < old_offset or q > len(segment):
            raise ValueError("invalid edit offsets")
        b = text.encode()
        if reverse and segment[p:q] != b:
            raise ValueError("inserted segment differs")
        result.extend((segment[old_offset:p], b"" if reverse else b))
        old_offset = q
    return b"".join((*result, segment[old_offset:]))


def locate(data, spans):
    lengths = {size for _, size, _ in spans}
    wanted = {(n, h): name for name, n, h in spans}
    positions = {}
    i = 0
    while i < len(data):
        for n in lengths:
            if i + n > len(data):
                continue
            name = wanted.get((n, sha(data[i:i+n])))
            if name:
                if name in positions:
                    raise ValueError("anchor not unique: " + name)
                positions[name] = i
        i = data.find(b"\n", i) + 1
        if i == 0:
            break
    if positions.keys() != {name for name, _, _ in spans}:
        raise ValueError("missing unique source span")
    return positions


def _apply_segments(data, reverse=False):
    old = [(name, nn, nh) if reverse else (name, on, oh)
           for name, on, oh, nn, nh, _ in SITES]
    positions = locate(data, old)
    changes = []
    for name, on, oh, nn, nh, edits in SITES:
        start = positions[name]
        stop = start + (nn if reverse else on)
        replacement = insertion_edits(data[start:stop], edits, reverse)
        if (len(replacement), sha(replacement)) != ((on, oh) if reverse else (nn, nh)):
            raise ValueError("changed segment does not match pin: " + name)
        changes.append((start, stop, replacement))
    cursor = 0
    chunks = []
    mv = memoryview(data)
    for start, stop, replacement in sorted(changes):
        if start < cursor:
            raise ValueError("source spans overlap")
        chunks.extend((mv[cursor:start], replacement))
        cursor = stop
    out = b"".join((*chunks, mv[cursor:]))

    return out


def checked(data, reverse=False):
    if CANDIDATE is None:
        raise ValueError("verification-only draft; exact combined pin unavailable")
    expected, target = (CANDIDATE, BASE) if reverse else (BASE, CANDIDATE)
    if (sha(data), len(data)) != expected:
        raise ValueError("source SHA-256 or length does not match pinned version")
    out = _apply_segments(data, reverse)
    if (sha(out), len(out)) != target:
        raise ValueError("output SHA-256 or length does not match pinned version")
    return out


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("input", type=Path)
    cli.add_argument("--to", type=Path, help="optional exclusive output, omit to verify only")
    cli.add_argument("--reverse", action="store_true")
    args = cli.parse_args()
    source = args.input.read_bytes()
    output = checked(source, args.reverse)
    if checked(output, not args.reverse) != source:
        raise ValueError("round-trip failed")
    if args.to is not None:
        if args.to.exists():
            raise FileExistsError(args.to)
        with tempfile.NamedTemporaryFile(dir=args.to.parent, delete=False) as fp:
            staging = Path(fp.name)
            try:
                fp.write(output)
                fp.flush()
                os.fsync(fp.fileno())
                os.link(staging, args.to)
            finally:
                staging.unlink()
    print(f"{sha(source)} -> {sha(output)}; exact round-trip")


if __name__ == "__main__":
    main()
