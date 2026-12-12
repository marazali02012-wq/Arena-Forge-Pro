#!/usr/bin/env python3
"""Read-only pre-Gradle gate for the approved Phase 28 Sefer+Yankı HTML."""
import argparse
import hashlib
import json
import re
from pathlib import Path

COMBINED="dc9d0b224eb436cb062794b463ead9ab18cde58fd3bb3b8871e84929d0422d2b"
BUILD_GRADLE="01e3468673bd30ecbe9b722f7e13b0bd047a5535d5cf6aba791ab1eb946ec744"
HTML_LEGACY=316
# Lower bound from the last artifact directly observed in this QA, NOT the Play floor.
OBSERVED_MINIMUM=316
LIMIT=2_100_000_000
# Exact Phase 28 markers follow the embedded intro assets at byte ~6.57M.
HEAD=7<<20
BLOCK=1<<20
META=re.compile(rb'<meta name="afp-build" content="v3\.60\.(\d+)" />')
TITLE=re.compile(rb'<title>Arena Forge Pro v3\.60\.(\d+)</title>')

def stream(path):
    with path.open('rb') as f:
        while b:=f.read(BLOCK):yield b

def version_codes(approved, floor):
    if not OBSERVED_MINIMUM<=floor<approved<=LIMIT:
        raise ValueError('An explicitly verified native version floor and a greater approved version are required')

def inspect_html(blocks, approved, floor, expected=COMBINED):
    version_codes(approved,floor)
    blocks=iter(blocks)
    prefix=[];prefix_size=0
    while prefix_size<HEAD:
        b=next(blocks,None)
        if b is None:break
        prefix.append(b);prefix_size+=len(b)
    head=b''.join(prefix)
    del prefix
    anchors=[]
    for pat in (META,TITLE):
        matches=list(pat.finditer(head))
        if len(matches)!=1:raise ValueError('Unique existing title and afp-build markers required')
        m=matches[0]
        if m.group(1)!=str(approved).encode():
            raise ValueError('Staged title and afp-build must match approved native version')
        anchors.append(m.span(1))
    restored=head
    for start,end in sorted(anchors,reverse=True):
        restored=restored[:start]+str(HTML_LEGACY).encode()+restored[end:]
    raw=hashlib.sha256(head);normalized=hashlib.sha256(restored);n=len(head)
    for chunk in blocks:
        raw.update(chunk);normalized.update(chunk);n+=len(chunk)
    if normalized.hexdigest()!=expected:
        raise ValueError('Packaged HTML is not exact combined gameplay after reversing only the two version stamps')
    return {'staged_html_sha256':raw.hexdigest(),'staged_html_bytes':n,
        'normalized_verified_html_sha256':expected,'native_version_code':approved,
        'verified_native_floor_supplied':floor,'metadata_only':True}

def preflight(root,approved,floor):
    version_codes(approved,floor)
    vp=(root/'version.properties').read_bytes()
    if vp!=f'versionCode={approved}\n'.encode():
        raise ValueError('Staged version.properties must match the explicitly approved native version')
    build=root/'app/build.gradle'
    with build.open('rb') as f:
        digest=hashlib.file_digest(f,'sha256').hexdigest()
    if digest!=BUILD_GRADLE:
        raise ValueError('Android wrapper Gradle changed; re-audit package, SDK, version and dependencies before build')
    report=inspect_html(stream(root/'app/src/main/assets/www/index.html'),approved,floor)
    return {**report,'wrapper_build_gradle_sha256':digest,'expected_release_package':'com.arenaforgepro.game',
        'apk_aab_build_or_signature_verified':False}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('private_staged_project',type=Path)
    parser.add_argument('--approved-version-code',required=True,type=int)
    parser.add_argument('--verified-native-floor',required=True,type=int)
    args=parser.parse_args()
    try:
        report=preflight(args.private_staged_project,args.approved_version_code,args.verified_native_floor)
    except (OSError,ValueError) as e:
        parser.exit(1,f'RED: {e}\n')
    print(json.dumps(report,indent=2))
