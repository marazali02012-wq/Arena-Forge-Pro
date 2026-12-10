#!/usr/bin/env python3
"""QA-only exact Seven+Q08 composition, no A01 or product update."""
import argparse
from hashlib import sha256
from pathlib import Path

BASE = 'd159429acc5be36a690835a61e3078fb202228d044fbcb36a0536284ba33daa8'
PATCH = 'bc2fe63705059d445dd534811b307698de918c5542862f9c9307c812263e3f32'
RESULT = '3a2f63f9f2067668df71e6700d0764050a87f14efadad4ef4970451bb9b103b1'
PEER = '205362b2842ffef77a902a3356b0f8d413528ff30bb37c373d4b4268ed7e1ddc'
SOLO = '316bdfee24c82bacf102ddae5821e3a9e87e9c895d191e0a18eba1346dbef63f'
TAIL = b'</body>'
Q08 = b'afpQ08ResultGuideCss'


def check(ok, what):
    if not ok:
        raise ValueError(what)


def digest(data):
    return sha256(data).hexdigest()


def compose(base, patch):
    check(digest(base) == BASE, 'not the exact seven-way without A01')
    check(digest(patch) == PATCH, 'not the reviewed Q08 script')
    check(base.count(TAIL) == 1 and Q08 not in base and b'</script>' not in patch, 'bad source anchor')
    insert = b'<script id="AFP_V320_Q08_RESULT_GUIDE">\n' + patch + b'\n</script>\n'
    result = base.replace(TAIL, insert + TAIL, 1)
    check(digest(result) == RESULT, 'candidate bytes differ')
    check(result.count(insert) == 1 and result.replace(insert, b'', 1) == base, 'reverse differs')
    return result, insert


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for arg in ('seven', 'q08_script', 'peer_base', 'standalone_q08', 'output'):
        p.add_argument(arg, type=Path)
    args = p.parse_args()
    seven, patch, peer, solo = (getattr(args, arg).read_bytes() for arg in ('seven', 'q08_script', 'peer_base', 'standalone_q08'))
    result, insert = compose(seven, patch)
    check(digest(peer) == PEER and digest(solo) == SOLO, 'isolated provenance hashes mismatch')
    check(solo.count(insert) == 1 and solo.replace(insert, b'', 1) == peer, 'isolated source insertion differs')
    for bad in (solo, result):
        try:
            compose(bad, patch)
        except ValueError as problem:
            check(str(problem) == 'not the exact seven-way without A01', 'wrong rejection')
        else:
            raise ValueError('cross-patch or double application accepted')
    with args.output.open('xb') as out:
        out.write(result)
    print(f'{digest(result)}  {len(result)} bytes; exact reverse, isolated parity, wrong-base/double-apply rejected')


if __name__ == '__main__':
    main()

# Verified narrow cross-patch fail-safe: exact previously-tested standalone
# result is the same byte insertion; using it as base and applying twice are
# both rejected before writing. This is not fresh gameplay/render acceptance.
# Existing standalone natural results: systems commits 27661ce / 60e493c.
# No source merge, A01 art, WebGL/Android or release change.
