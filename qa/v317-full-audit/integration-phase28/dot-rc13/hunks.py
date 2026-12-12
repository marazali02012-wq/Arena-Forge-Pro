# Derive minimal unique (old,new) hunks between a base and a candidate HTML (line-level diff + context until unique).
import difflib, json, sys, hashlib
base=open(sys.argv[1],'rb').read(); out={}
for name,path in [a.split('=',1) for a in sys.argv[3:]]:
    cand=open(path,'rb').read()
    A=base.split(b'\n'); Bn=cand.split(b'\n')
    sm=difflib.SequenceMatcher(None,A,Bn,autojunk=False)
    edits=[]
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal': continue
        ctx=1
        while True:
            lo=max(0,i1-ctx); hi=min(len(A),i2+ctx)
            old=b'\n'.join(A[lo:hi]); new=b'\n'.join(A[lo:i1]+Bn[j1:j2]+A[i2:hi])
            if base.count(old)==1: break
            ctx+=1
        edits.append((old,new))
    d=base
    for o,n in edits: assert d.count(o)==1; d=d.replace(o,n,1)
    assert d==cand, name
    out[name]={'candidate_sha256':hashlib.sha256(cand).hexdigest(),'delta':len(cand)-len(base),'edits':[{'old_hex':o.hex(),'new_hex':n.hex(),'count':1} for o,n in edits]}
    print(name,len(edits),'hunks',len(cand)-len(base))
json.dump(out,open(sys.argv[2],'w'),indent=1)
