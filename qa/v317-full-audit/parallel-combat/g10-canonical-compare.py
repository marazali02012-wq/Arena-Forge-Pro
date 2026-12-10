from pathlib import Path
import json,sys
S,C,N,M=[json.loads((Path(d)/'trace.json').read_text()) for d in sys.argv[1:5]]
assert S['sha']==N['sha']=='c4e5166092458115ceda139239786023d073c0fefc1f26b1076b1a938a2d238e'
assert C['sha']==M['sha']=='0fd1a8f3b2d9bc984e03b9485e1b73cecf26ff827bdbaee86c96c26610c50f1e'
assert len(C['rows'])==4 and set(N['rows'])==set(M['rows'])=={'740-ally-single','740-ally-blue'}
def mech(r):return {k:r[k] for k in ('ts','state','portal','gameRng','fallen')}
def dome(r):return [q for q in r['draws'] if q['active'][0]=='dome']
def geo(r):return [(q['active'],q['z'],q['t']) for q in dome(r)]
def maxv(rows,key):return max(s[key] for r in rows for s in r['overlay'] if s)
h={}
for k,Q in C['rows'].items():
 P=S['rows'][k]
 assert len(P)==len(Q)==145 and all(mech(p)==mech(q) and geo(p)==geo(q) for p,q in zip(P,Q))
 a,b=maxv(P,'max'),maxv(Q,'max')
 assert a>=200 and b<=111 and maxv(P,'high')==160 and maxv(Q,'high')==0
 h[k]={'ticks':145,'peakAlpha':[a,b],'peakMeanAlpha':[maxv(P,'mean'),maxv(Q,'mean')],'highArea':[maxv(P,'high'),maxv(Q,'high')]}
for k,P in N['rows'].items():
 Q=M['rows'][k]
 assert len(P)==len(Q)==145 and any(dome(r) for r in P)
 assert max(len(dome(r)) for r in P)==1
 assert all(mech(p)==mech(q) and dome(p)==dome(q) and p['overlay']==q['overlay'] for p,q in zip(P,Q)),k
 fds=sorted({int(q['z'][0]/192)+4*int(q['z'][1]/96) for r in P for q in dome(r)})
 assert {8,9,10,11,12,13,14,15}<=set(fds)
 h[k]={'unchangedTicks':len(P),'drawTicks':sum(bool(dome(r)) for r in P),'unchangedCrackAndBreakFrames':fds}
print(json.dumps(h,indent=2))
