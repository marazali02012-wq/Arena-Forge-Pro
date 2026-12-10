#!/usr/bin/env python3
"""A01 walk-only V2 audited composition; no publish or recovery writes."""
import base64, json, re, sys, zipfile
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from PIL import Image

OLD='58bfcee65a629e73d828ad19e85f92cc8721f63cc6ae7d3f4ef071a77fca069c'
NEW='490d4b0c7ccbcff46806796bb5d7944dae6e2cecf93995c6ab9e502a07d5cbf9'
CONTROL='06fb34214e8a5029ea49b03edecba25033b167719fa2d78a37b4b7810e72efce'
STACK='8980d308e030e182d8d7ef7cdd3a08aac540cdc9cd06c2fd108dfb4c768c0351'
ZIP='54c99a99b3ebda90c4fbabec897a8fcea0a9b02ace79ccda1c65080472c9f8e7'
ID=b'afn_gece_yirticisi/walk'
def h(x): return sha256(x).hexdigest()
def read(p,w):
    x=p.read_bytes()
    if h(x)!=w: raise ValueError('inexact input '+p.name)
    return x
def require(v,msg):
    if not v: raise ValueError(msg)
def edit(x,pairs,reverse=False):
    for a,b in pairs:
        require(x.count(a)==1 and (reverse or x.count(b)==0),'anchor missed/ambiguous')
        x=x.replace(a,b,1)
    return x
def m(x):
    a=re.findall(rb'"((?:afn|af37)_[a-z0-9_]+/(?:idle|walk|attack|hurt|skill|death))":"data:image/webp;base64,([^"]+)"',x)
    require(len(a)==len(dict(a)),'sprite key ambiguity')
    return dict(a)

stock,control,stack,z,out=map(Path,sys.argv[1:])
old,control,stack=read(stock,OLD),read(control,CONTROL),read(stack,STACK)
raw=read(z,ZIP)
require(len(raw)==2976717,'ZIP length')
with zipfile.ZipFile(BytesIO(raw)) as arc:
    names={'apply.py','build.py','test.cjs','pairs.json','landmarks.json','RESULT.json','RAPOR.md','walk_lock.webp','walk_preview.gif','contact_sheet.png'}
    require(set(arc.namelist())==names and len(arc.namelist())==len(names) and arc.testzip() is None,'ZIP listing/CRC')
    meta=json.loads(arc.read('landmarks.json'))
    require(meta['base_sha256']==OLD and meta['candidate_sha256']==NEW,'ZIP metadata')
    raster=arc.read('walk_lock.webp')
    require(h(raster)==meta['new_walk_sha256']=='8ec7e66ed95cf7c8a21f394a7222128918ed62d98e67ded3139aaf52bd895e93','atlas SHA')
    with Image.open(BytesIO(raster)) as im:
        require(im.format=='WEBP' and im.size==(1920,960) and im.mode=='RGBA','atlas format')
    pairs=[tuple(base64.b64decode(v,validate=True) for v in a) for a in json.loads(arc.read('pairs.json'))]
require(len(pairs)==5,'hunk count')
rev=[(b,a) for a,b in reversed(pairs)]
raw_delta=edit(old,pairs)
require(h(raw_delta)==NEW and edit(raw_delta,rev,True)==old,'original isolated proof')
candidate=edit(control,pairs)
require(edit(candidate,rev,True)==control,'exact composed reverse')
before,after=m(control),m(candidate)
require(before.keys()==after.keys() and len(before)==112,'all sprite keys retained')
require({k for k in before if before[k]!=after[k]}=={ID},'nonwalk sprite changed')
require(h(base64.b64decode(before[ID]))=='4aa58e72ea2a03c6725db6e47023f8f800c9ba53539aeed4419a932660ac0eab' and base64.b64decode(after[ID])==raster,'embedded raster mismatch')
for frag in (b'function af316DrawGraves(',b'<script id="AFP_V320_Q08_RESULT_GUIDE">',b'function afp298Emit('):
    require(all(t.count(frag)==1 for t in (stack,control,candidate)),'existing draw marker missing')
    def span(t):
        o=t.index(frag)
        return t[o:o+1000]
    require(span(stack)==span(control)==span(candidate),'existing grave/Q08/emitter changed')
require(h(candidate)=='c4e5166092458115ceda139239786023d073c0fefc1f26b1076b1a938a2d238e','wrong combined output')
with out.open('xb') as f:f.write(candidate)
print(h(candidate),len(candidate))

# Provenance: artwork commit 05d7838c8040afd67305b155598634aebfc02ad0;
# prepare CONTROL by taking compose-a01.py from 31f1cd85 and staging the
# five original atlases on exact STACK 8980d308. The original job's old
# target hash must not be bypassed: build new target with approved matching
# 11 original hunks, then verify full expected CONTROL SHA here.
# For V2 this independently reviews pairs as data; executes no ZIP script,
# exact reverse and audited asset map. Q08/A07/A12 and grave anchor intact.
# No visual, natural-lifecycle, FPS or hardware acceptance from this file.
