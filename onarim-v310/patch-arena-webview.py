#!/usr/bin/env python3
"""Scoped legacy WebView compatibility for Arena mode entry; never change combat."""
import argparse
import re
from pathlib import Path

MARK = '<style id="af310-arena-webview-compat">'
ANCHOR = '<style id="af219-mode-interiors">'
CSS = '''<style id="af310-arena-webview-compat">
@supports not (inset:0) {
  #afxModeScreen.af219-mode[data-mode="arena"] {
    top:0!important;right:0!important;bottom:0!important;left:0!important;
  }
  #afxModeScreen.af219-mode[data-mode="arena"] > .afx-msBg,
  #afxModeScreen.af219-mode[data-mode="arena"] > .afx-msBg::after {
    top:0;right:0;bottom:0;left:0;
  }
}
@supports not (height:1dvh) {
  html.afx369:not(#_1):not(#_2):not(#_3) #afxModeScreen.af219-mode[data-mode="arena"] {
    --mode-space:clamp(6px,1.3vh,13px);
  }
  html.afx369:not(#_1):not(#_2):not(#_3) #afxModeScreen.af219-mode[data-mode="arena"] > .afx-msHead {
    min-height:clamp(38px,11vh,58px)!important;
  }
  html.afx369:not(#_1):not(#_2):not(#_3) #afxModeScreen.af219-mode[data-mode="arena"] .af220-ar-actions {
    min-height:clamp(42px,12.5vh,65px);
  }
}
</style>'''

def patch(source):
    if source.count(ANCHOR) != 1 or MARK in source:
        raise ValueError('unexpected or already patched Arena style')
    # Require the verified source layout and failing viewport shorthand.
    for token in ('#afxModeScreen{position:fixed;inset:0;', '--mode-space:clamp(6px,1.3dvh,13px);', '.af220-ar-actions {'):
        if token not in source:
            raise ValueError('missing source layout anchor: '+token)
    end = source.index('</style>', source.index(ANCHOR)) + len('</style>')
    return source[:end] + '\n' + CSS + source[end:]

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    if a.source.resolve() == a.output.resolve():
        p.error('use a separate candidate output')
    a.output.write_bytes(patch(a.source.read_bytes().decode('utf-8')).encode('utf-8'))
