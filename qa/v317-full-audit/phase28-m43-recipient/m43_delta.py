#!/usr/bin/env python3
"""Reversible insertion-only M43 patch; no original game bytes or assets bundled."""
import argparse
import hashlib
import os
from pathlib import Path
import tempfile

BASE = ("bb5644046840fb34c8e6b80e56da323f2a600efae54ccd616020b8229d93eef9", 116057809)
CANDIDATE = ("9ae3938651170def15fc214fa08dd09d7f7a988e780e1ec13195cb3698a71de9", 116058213)

# Name, old length/hash, new length/hash, (old/new relative offsets, new text).
SITES = (('store_owner',
  28,
  '18d2036f1a70a57435fd4932675079a4157c97355e0330a150330ba11cf9cb17',
  65,
  'c797f7abd77afbf66e047397627e64564363e97065fc620b8b444841a33f6633',
  ((0, 0, 'const afM43HolyOwners=new WeakMap();\n'),)),
 ('scope_recipient',
  101,
  'a84df4190f11af5c1ec56f529570e7d5e3d8b13bb382211ff36edee6c0eee91b',
  416,
  '8b18b759c75ad1c7b2c9feb4de2db2f98b35699c834afe83c5c48b55068822b9',
  ((0,
    0,
    "  const holyImpact=f.card==='af37_isik_sifacisi'&&name==='fx_holy_light'&&from===4&&to===11;\n"
    '  const holyOwner=holyImpact?afM43HolyOwners.get(f):null;\n'),
   (10,
    161,
    'holyImpact?(holyOwner&&holyOwner.team===f.team&&holyOwner.lane===f.lane&&holyOwner.hp>0&&Math.abs(holyOwner.x-f.x0)<.012&&units.includes(holyOwner)?holyOwner:null):'))),
 ('record_recipient',
  61,
  'ef3fa7c2db3b59be8155e97e7b18f8fc77b01ac753bf167e4fb77b34591380e9',
  113,
  'e76fc7972f8095ac30c4faf66796aa0d15f9815fb9be60c5fa30a96f4b984892',
  ((4, 4, 'const holy='), (61, 72, '\n    if(holy)afM43HolyOwners.set(holy,t);'))))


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


def checked(data, reverse=False):
    expected, target = (CANDIDATE, BASE) if reverse else (BASE, CANDIDATE)
    if (sha(data), len(data)) != expected:
        raise ValueError("source SHA-256 or length does not match pinned version")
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
