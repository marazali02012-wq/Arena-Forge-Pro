#!/usr/bin/env python3
"""Expand only AF207's six equal-specificity :is() selectors for old WebView."""
import argparse
import hashlib
import json
from pathlib import Path

BASE = '4f25439781444e24fc04485e3ce697ccfd6485e085bfeb006a5abf55c29b988f'
CLASSES = ('.profile', '.resource', '.tool', '.button', '.arrow')
ACTIONS = ('achievements', 'events', 'shop')


def expand(css):
    rules = []
    for suffix in ('::after', '::before'):
        rules.append(('.frame :is('+','.join(CLASSES)+')'+suffix,
                      ','.join('.frame '+c+suffix for c in CLASSES)))
    rules.append(('.frame :is(button):active:not(:disabled)', '.frame button:active:not(:disabled)'))
    attrs = ['[data-home-action="'+a+'"]' for a in ACTIONS]
    # Replace the longer selectors first; each rule includes its opening brace.
    for suffix in (' .icon', ' b', ''):
        rules.append(('.frame .dock :is('+','.join(attrs)+')'+suffix+'{',
                      ','.join('.frame .dock '+a+suffix for a in attrs)+' {'))
    for old, new in rules:
        if css.count(old) != 1:
            raise ValueError('unexpected home selector: '+old)
        css = css.replace(old, new, 1)
    if ':is(' in css:
        raise ValueError('unhandled home :is selector')
    return css


def patch(raw):
    if hashlib.sha256(raw).hexdigest() != BASE:
        raise ValueError('not exact FTUE candidate')
    s = raw.decode('utf-8')
    a = s.index('<script id="af207-home-ui">')
    b = s.index('</script>', a)
    start = s.index('const styleText=', a, b)+len('const styleText=')
    css, length = json.JSONDecoder().raw_decode(s[start:])
    assert s[start:start+length] == json.dumps(css, ensure_ascii=False)
    return (s[:start]+json.dumps(expand(css), ensure_ascii=False)+s[start+length:]).encode('utf-8')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    if a.source.resolve() == a.output.resolve():
        p.error('separate output required')
    a.output.write_bytes(patch(a.source.read_bytes()))
