#!/usr/bin/env python3
"""Immutable independent nine-fix source, one mmap then streamed patch pieces."""
import argparse,importlib,json,mmap,os
from pathlib import Path
from hashlib import sha1
import sys
import prior_compose as stream
import merge_verified as merge_verified
import merge_season as merge_season
import merge_trophy as merge_trophy
import merge_sky as merge_sky
import social_session as social_session
import state_epoch as state_epoch
import state_order as state_order
import apply_profile_epoch as apply_profile_epoch
HEAD='6337026eb12f6d9a9464bce14c4f6d1e4b1bbc28'
BLOBS={"merge_verified.py":"35543e80347a184853d99c309d8fe6895fb1993d","merge_season.py":"6f783454106147faf124104b855c4e9a61d659d2","merge_trophy.py":"6200c362bf0f6833fa4954dc88036539eaf080af","merge_sky.py":"34e8a0dc2203516b3e4f8dd67693a0ef7f865b2c","social_session.py":"e5228cb2d93073ab9409a80503cd8e2b4f672cb2","state_epoch.py":"8fef43ebc9c5ac9249b145dae4f1ea401d87e8a5","state_order.py":"b20ce016dcffca76f2753e0d76be9879eaee7892","apply_profile_epoch.py":"3474fe33a3fb089233a3e2011b8c9837cc33e498"}
def assert_ok(condition,why):
    if not condition:raise ValueError(why)
def change(data,edits):
    for old,new in edits:data=stream.replace(data,old,new)
    return data
def build(original):
    for name,pin in BLOBS.items():
        raw=Path(__file__).with_name(name).read_bytes()
        assert_ok(sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==pin,'Git blob mismatch '+name)
    prior,pr=stream.validate(original)
    assert_ok(stream.digest(prior)==social_session.BASE,'Independent initial two-patch SHA')
    groups=(
        ('social affinity',social_session.BASE,((social_session.START,social_session.NEW_START),(social_session.END,social_session.NEW_END))),
        ('social order',state_order.BASE,((state_order.OLD,state_order.NEW),)),
        ('social epoch',state_epoch.BASE,((state_epoch.OLD,state_epoch.NEW),(state_epoch.EVENT,state_epoch.EVENT_NEW))),
        ('season',merge_season.PRIOR,merge_season.EDITS),
        ('trophy',merge_trophy.PRIOR,merge_trophy.EDITS),
        ('sky',merge_sky.PRIOR,merge_sky.EDITS),
        ('profile epoch',apply_profile_epoch.BASE,apply_profile_epoch.EDITS),
    )
    data=prior;delta=[]
    for name,q,edits in groups:
        assert_ok(stream.digest(data)==q,'Stage input mismatch: '+name)
        after=change(data,edits)
        # Some source anchors are proper prefixes of replacements; verify unique
        # reverse anchors directly, then compare complete input bytes.
        recovered=after
        for old,new in reversed(edits):
            hits=list(stream.offsets(recovered,new))
            assert_ok(len(hits)==1,'Ambiguous reverse anchor')
            i=hits[0]
            recovered=[*stream.subparts(recovered,0,i),(old,0,len(old)),*stream.subparts(recovered,i+len(new),stream.total(recovered))]
        assert_ok(stream.equal(data,recovered),'Round trip mismatch: '+name)
        delta.append({'step':name,'input':q,'output':stream.digest(after),'bytes':stream.total(after)})
        data=after
    return data,{'source_head':HEAD,'stock_sha256':pr['base_sha256'],'initial_group':pr,'remote_blobs':BLOBS,
                 'pipeline':delta,'final_sha256':stream.digest(data),'bytes':stream.total(data),'reversible_each_stage':True}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('--output',type=Path);a=p.parse_args()
    with a.source.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as mm:
        final,meta=build([(mm,0,len(mm))])
        if a.output:
            with a.output.open('xb') as w:
                for piece in stream.chunks(final):w.write(piece)
            os.chmod(a.output,0o444)
            assert_ok(__import__('hashlib').file_digest(a.output.open('rb'),'sha256').hexdigest()==meta['final_sha256'],'Materialized output mismatch')
        print(json.dumps(meta,indent=2))
