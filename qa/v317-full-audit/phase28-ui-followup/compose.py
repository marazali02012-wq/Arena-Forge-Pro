#!/usr/bin/env python3
"""Stream only the accepted Season, Trophy receipt and Sky guide UI edits."""
from argparse import ArgumentParser
from hashlib import sha1
from itertools import permutations
import json,mmap
from pathlib import Path
import prior_compose as parent
import season_patch as season
import trophy_patch as trophy
import sky_patch as sky

REMOTE={
 'prior_compose.py': ('614c344bb0937d5ad77a66c4d878a809a9b5d7c6','5bfb7732fda1a0f0e91512c1cdd2302d626906a7'),
 'season_patch.py': ('b2aa59ded716e4e3630dade4c5570e579fff3d75','53254d3da0bb7244f809d6adbf58b2d358f70ea4'),
 'trophy_patch.py': ('c5be1eb8868035b709441a442b60a0e0ac7682fe','e3ca67d14876e523494ca1217d645c8301d5def8'),
 'sky_patch.py': ('343d9c030aaee20f2fd156d8b4cdfac0284e1470','6d98e965b5b1d6a4b7991f77eac4ef32d1c65758'),
}
PATCHES={'season':season.EDITS,'trophy':trophy.EDITS,'sky':tuple((a.encode(),b.encode()) for a,b in sky.MARKS)}
INDIV={
 'season':'2fe02908b84519709802d3782190ad81e70a32eb8eda096022f1a9ff448a6da2',
 'trophy':'e36719358c941e88cff81fcc935f99c752b7fad71a3edf01f7f99858ea2edf90',
 'sky':'4e8cafa816ce7e49b669c9ebf019a65e85eb73ecfa8e1adee29e581ad2c6d5e7',
}
PIN='a3fb7defeb4084006684f3438ce3f964bbcb7a198d4ac1b878b8c68de7b5c2e0'

def check(ok,why):
    if not ok: raise ValueError(why)

def check_provenance():
    for filename,(_,expected) in REMOTE.items():
        blob=Path(__file__).with_name(filename).read_bytes()
        got=sha1(b'blob '+str(len(blob)).encode()+b'\0'+blob).hexdigest()
        check(got==expected,'Verified remote blob does not match '+filename)
    check(season.BASE==trophy.BASE==sky.BASE==parent.BASE,'Individual source pins differ')

def locate(parts,patches,reverse=False):
    spans=[]
    for group,pairs in patches.items():
        for j,(a,b) in enumerate(pairs):
            if reverse:a,b=b,a
            hits=list(parent.offsets(parts,a))
            check(len(hits)==1,'Non-unique anchor '+group+str(j))
            if b not in a:
                check(next(parent.offsets(parts,b),None) is None,'Destination already present '+group+str(j))
            spans.append((hits[0],hits[0]+len(a),group,j,a,b))
    spans.sort()
    check(all(a[1]<=b[0] for a,b in zip(spans,spans[1:])),'Overlapping patch offsets')
    return spans

def splice(parts,spans):
    pos=0
    result=[]
    for lo,hi,_,_,a,b in spans:
        result.extend(parent.subparts(parts,pos,lo))
        check(b''.join(parent.chunks(parent.subparts(parts,lo,hi)))==a,'Exact span assertion failed')
        result.append((b,0,len(b)))
        pos=hi
    result.extend(parent.subparts(parts,pos,parent.total(parts)))
    return result

def ordered(parts,spans,groups):
    progress=[]
    for group in groups:
        block=[]
        for a,z,g,j,old,new in spans:
            if g!=group:continue
            offset=sum(len(n)-len(o) for p,q,_,_,o,n in progress if q<=a)
            block.append((a+offset,z+offset,g,j,old,new))
        parts=splice(parts,block)
        progress.extend(x for x in spans if x[2]==group)
    return parts

def validate(parts):
    check_provenance()
    seen=parent.digest(parts)
    if seen==parent.BASE:
        stock=parts
        prior,_=parent.validate(parts)
    elif seen==parent.M:
        prior=parts
        stock,_=parent.validate(parts,True)
    else:raise ValueError('Requires exact private 614c344 HTML or its canonical root')
    original_spans=locate(stock,PATCHES)
    indiv={g:parent.digest(splice(stock,[x for x in original_spans if x[2]==g])) for g in PATCHES}
    for g,pin in INDIV.items():
        if pin:check(indiv[g]==pin,'Individual candidate diverged: '+g)
    prior_spans=locate(prior,PATCHES)
    protected=locate(prior,{'sefer':((parent.B,parent.A),),'echo':((parent.D,parent.C),)})
    check(all(x[1]<=y[0] or y[1]<=x[0] for x in prior_spans for y in protected),'Prior accepted patch overlapped')
    combined=splice(prior,prior_spans)
    final=parent.digest(combined)
    if PIN:check(final==PIN,'Combined output diverged from its independent hash pin')
    reverse=locate(combined,PATCHES,True)
    protected_after=locate(combined,{'sefer':((parent.B,parent.A),),'echo':((parent.D,parent.C),)})
    check(len(protected_after)==len(protected)==2,'Prior accepted anchors not preserved')
    for order in permutations(PATCHES):
        check(parent.equal(combined,ordered(prior,prior_spans,order)),'Forward order changed bytes: '+str(order))
        check(parent.equal(prior,ordered(combined,reverse,order)),'Reverse order changed 614c344 bytes: '+str(order))
    # Independent one-pass construction directly from the canonical file.
    all_five=locate(stock,{**PATCHES,'sefer':((parent.A,parent.B),),'echo':((parent.C,parent.D),)})
    check(parent.equal(combined,splice(stock,all_five)),'Independent five-group output differs')
    return combined, {'input_sha256':seen,'canonical_sha256':parent.BASE,'prior_sha256':parent.M,
        'combined_sha256':final,'bytes':parent.total(combined),'individual_sha256':indiv,
        'source_commits_and_blobs':REMOTE,
        'new_offsets_in_prior':{g:[[a,z] for a,z,k,_,_,_ in prior_spans if k==g] for g in PATCHES},
        'protected_offsets_in_prior':{k:[a,z] for a,z,k,_,_,_ in protected},
        'candidate_anchor_count':len(prior_spans),'forward_orders_verified':6,'reverse_orders_verified':6,
        'independent_canonical_equals_composition':True,'prior_echo_and_campaign_bytes_unchanged':True,
        'combined_runtime_status':'NOT RUN'}

if __name__=='__main__':
    cli=ArgumentParser(description=__doc__)
    cli.add_argument('source',type=Path)
    cli.add_argument('--output',type=Path)
    cli.add_argument('--reverse',action='store_true',help='Restore exact prior dc9d0b candidate from combined HTML')
    args=cli.parse_args()
    with args.source.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as mm:
        parts=[(mm,0,len(mm))]
        if args.reverse:
            check(parent.digest(parts)==PIN,'Wrong combined candidate SHA for rollback')
            material=splice(parts,locate(parts,PATCHES,True))
            check(parent.digest(material)==parent.M,'Rollback did not restore prior exact bytes')
            restored,report=validate(material)
            check(parent.equal(restored,parts),'Rollback replay does not reproduce exact input')
            report['rollback_sha256']=parent.M
        else:material,report=validate(parts)
        if args.output:
            with args.output.open('xb') as to:
                for b in parent.chunks(material):to.write(b)
        print(json.dumps(report,indent=2))
