"""Pinned localhost smoke input backed by mmap and streaming piece buffers."""
import mmap
from compose import PIN,PATCHES,check,check_provenance,locate,splice
from prior_compose import A,B,C,D,BASE,M as PRIOR,chunks,digest,replace,total

def material(source):
    check_provenance()
    f=source.open('rb')
    mm=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
    p=[(mm,0,len(mm))]
    sha=digest(p)
    if sha==BASE:
        prior=replace(replace(p,A,B),C,D)
    else:
        prior=p
    check(digest(prior)==PRIOR,'Wrong pinned prior HTML')
    target=splice(prior,locate(prior,PATCHES))
    check(digest(target)==PIN,'Wrong pinned combined HTML')
    return f,mm,prior,target
