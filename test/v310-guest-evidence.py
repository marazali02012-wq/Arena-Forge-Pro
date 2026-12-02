#!/usr/bin/env python3
"""Offline audit of real guest-flow artifacts; no game changes or synthetic screenshots."""
import argparse
import hashlib
import io
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path, PurePosixPath
from zipfile import ZipFile
from PIL import Image

SIZE = (740, 360)
PACKAGE = 'com.arenaforgepro.game.v310test'
STAGES = [('guest-before', 'Misafir olarak oyna', True), ('guest-after', 'ARENA', False), ('arena-panel', 'SAVAŞ', False)]


def audit(path):
    result = {'sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'stages': {}}
    with ZipFile(path) as z:
        bad = z.testzip()
        if bad:
            raise ValueError('corrupt ZIP entry: '+bad)
        def load(name):
            matches = [p for p in z.namelist() if PurePosixPath(p).name == name]
            if len(matches) != 1:
                raise ValueError(f'{name}: expected one entry, found {len(matches)}')
            return z.read(matches[0])
        for stage, label, prefix in STAGES:
            record = {'passed': False}
            result['stages'][stage] = record
            try:
                with Image.open(io.BytesIO(load(stage+'.png'))) as im:
                    if im.format != 'PNG' or im.size != SIZE:
                        raise ValueError(f'incorrect image {im.format} {im.size}')
                    pixels = Counter(im.convert('RGB').getdata())
                record['colors'] = len(pixels)
                record['dominant_fraction'] = round(max(pixels.values())/(SIZE[0]*SIZE[1]), 6)
                record['nonblank'] = len(pixels)>=8 and record['dominant_fraction']<.995
                root = ET.fromstring(load(stage+'.xml'))
                rects = []
                for node in root.iter('node'):
                    a=node.attrib
                    text=a.get('text','')
                    if not (text.startswith(label) if prefix else text.strip()==label):
                        continue
                    if a.get('package')!=PACKAGE or a.get('class')!='android.widget.Button' or a.get('enabled')!='true' or a.get('clickable')!='true':
                        continue
                    m=re.fullmatch(r'\[(\d+),(\d+)\]\[(\d+),(\d+)\]',a.get('bounds',''))
                    if m:
                        l,t,r,b=map(int,m.groups())
                        rects.append({'bounds':[l,t,r,b],'width':r-l,'height':b-t,'within_screen':0<=l<r<=SIZE[0] and 0<=t<b<=SIZE[1]})
                record['buttons']=rects
                valid=[r for r in rects if r['within_screen'] and r['width']>=24 and r['height']>=24]
                record['passed']=record['nonblank'] and len(valid)==1
            except (ValueError, OSError, ET.ParseError) as exc:
                record['error']=str(exc)
        try:
            runtime=load('runtime.txt').decode('utf-8',errors='replace')
            result['fatal_runtime']=bool(re.search(r'FATAL EXCEPTION',runtime))
        except ValueError:
            result['fatal_runtime']=None
    result['passed']=all(x['passed'] for x in result['stages'].values()) and result['fatal_runtime'] is False
    result['scope']='pixel and accessibility evidence only; not a hit-test, human visual acceptance, or full match'
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('artifact',type=Path)
    a=p.parse_args()
    report=audit(a.artifact)
    print(json.dumps(report,indent=2))
    raise SystemExit(0 if report['passed'] else 1)
